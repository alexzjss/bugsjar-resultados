# -*- coding: utf-8 -*-
"""painel - interface de terminal para o mvnlote (Bugs.jar, `mvn test` puro em lotes).

  python painel.py            abre o painel
  python painel.py --auto     abre e ja inicia o lote com as ultimas escolhas (usado no boot)
  python painel.py --instalar cria o atalho na Area de Trabalho e no Menu Iniciar
  python painel.py --ascii    sem simbolos Unicode (console antigo)

O lote roda num processo separado: fechar o painel nao para o lote; reabrir o painel reconecta.
So usa a biblioteca padrao do Python (Windows).
"""
import collections
import ctypes
import json
import msvcrt
import os
import re
import statistics
import subprocess
import sys
import threading
import time
from pathlib import Path

import mvnlote as M

HERE = M.HERE
PREFS = HERE / "painel.json"
STDOUT_LOG = M.OUT / "_rodar.stdout.log"
LAUNCHER = HERE / "Lote-BugsJar.cmd"
NOME_ATALHO = "Lote Bugs.jar.lnk"
STARTUP = Path(os.environ.get("APPDATA", "")) / r"Microsoft\Windows\Start Menu\Programs\Startup" / NOME_ATALHO
NCPU = os.cpu_count() or 4

# Estimativa inicial por bug (GB de pico, nucleos medios) enquanto nao ha medidas reais do projeto.
# Maven com -Xmx1536m + JVM do Surefire; e substituida pela mediana de ram_pico_mb/cpu_s dos result.json.
PERFIL_PADRAO = {
    "accumulo": (2.2, 1.5), "camel": (2.0, 1.2), "commons-math": (1.0, 1.0), "flink": (2.5, 1.5),
    "jackrabbit-oak": (1.8, 1.3), "logging-log4j2": (1.8, 1.2), "maven": (1.2, 1.2), "wicket": (1.4, 1.2),
}
RESERVA_GB = 1.0   # deixada para o sistema na recomendacao de workers

# ------------------------------------------------------------------------------------------------ terminal

ASCII = "--ascii" in sys.argv
if ASCII:
    SPIN, CHEIO, VAZIO, BOLA, RAMO, ESQ, DIR, ESTRELA = list("-\\|/"), "#", ".", "*", "\\_", "<", ">", "*"
else:
    SPIN = ["·", "✢", "✳", "✶", "✻", "✽", "✻", "✶", "✳", "✢"]
    CHEIO, VAZIO, BOLA, RAMO, ESQ, DIR, ESTRELA = "█", "░", "●", "⎿", "◀", "▶", "✻"

LARANJA = (215, 119, 87)   # tom do Claude Code
CORES = {
    "lar": "38;2;215;119;87", "lar2": "38;2;245;170;140", "dim": "38;5;244", "dim2": "38;5;238",
    "ok": "38;2;78;186;101", "err": "38;2;255;107;128", "warn": "38;2;255;193;7", "azul": "38;2;120;160;255",
    "b": "1", "": "",
}


def preparar_console():
    k = ctypes.windll.kernel32
    k.SetConsoleOutputCP(65001)
    h = k.GetStdHandle(-11)
    modo = ctypes.c_uint32()
    if k.GetConsoleMode(h, ctypes.byref(modo)):
        k.SetConsoleMode(h, modo.value | 0x0004)  # ENABLE_VIRTUAL_TERMINAL_PROCESSING
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    k.SetConsoleTitleW("Lote Bugs.jar")
    sys.stdout.write("\x1b[?1049h\x1b[?25l")
    sys.stdout.flush()


def restaurar_console():
    sys.stdout.write("\x1b[0m\x1b[?25h\x1b[?1049l")
    sys.stdout.flush()


class L:
    """Uma linha com trechos coloridos, cortada pela largura visivel."""

    def __init__(self, *partes):
        self.p = []
        for x in partes:
            self.add(*x) if isinstance(x, tuple) else self.add(x)

    def add(self, txt, cor=""):
        self.p.append((str(txt), cor))
        return self

    def largura(self):
        return sum(len(t) for t, _ in self.p)

    def render(self, w):
        out, usado = [], 0
        for t, c in self.p:
            if usado >= w:
                break
            t = t[: w - usado]
            usado += len(t)
            sgr = ";".join(CORES.get(x, x) for x in c.split()) if c else ""
            out.append(f"\x1b[{sgr}m{t}\x1b[0m" if sgr else t)
        return "".join(out)


def barra(frac, n, cor="lar"):
    frac = max(0.0, min(1.0, frac or 0))
    k = round(frac * n)
    return [(CHEIO * k, cor), (VAZIO * (n - k), "dim2")]


def brilho(txt, t):
    """Texto laranja com um brilho que percorre as letras (como o verbo do spinner do Claude Code)."""
    pos = int(t * 12) % (len(txt) + 8) - 4
    return [(ch, "lar2" if abs(i - pos) <= 1 else "lar") for i, ch in enumerate(txt)]


def dur(s):
    s = int(max(0, s or 0))
    if s >= 3600:
        return f"{s // 3600}h{s % 3600 // 60:02d}m"
    if s >= 60:
        return f"{s // 60}m{s % 60:02d}s"
    return f"{s}s"


def horas(s):
    if s is None:
        return "?"
    return f"{s / 3600:.1f} h" if s >= 3600 else f"{s / 60:.0f} min"


# ------------------------------------------------------------------------------------------------- sistema

class _MEM(ctypes.Structure):
    _fields_ = [("dwLength", ctypes.c_uint32), ("dwMemoryLoad", ctypes.c_uint32)] + \
               [(n, ctypes.c_uint64) for n in ("TotalPhys", "AvailPhys", "TotalPage", "AvailPage", "TotalVirt",
                                               "AvailVirt", "AvailExt")]


def memoria_gb():
    m = _MEM()
    m.dwLength = ctypes.sizeof(m)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return m.TotalPhys / 2**30, m.AvailPhys / 2**30


def ler_json(p, padrao=None):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return padrao


def lote_pid():
    try:
        pid = int(M.LOCK.read_text().strip())
    except (OSError, ValueError):
        return None
    return pid if pid and M.pid_vivo(pid) else None


def iniciar_lote(prefs):
    """Grava os workers no config.json (o lote o rele a cada 10 s) e inicia `mvnlote.py rodar` destacado."""
    ajustar_workers(prefs)
    args = [sys.executable, str(HERE / "mvnlote.py"), "rodar"]
    sel = [p for p in M.PROJETOS if p in prefs["projetos"]]
    if len(sel) < len(M.PROJETOS):
        args += ["--projetos", *sel]
    if prefs["jdk"] != "8":
        args += ["--jdk", prefs["jdk"]]
    M.OUT.mkdir(parents=True, exist_ok=True)
    with open(STDOUT_LOG, "ab") as log:
        log.write(f"\n# {M.agora()} painel: {' '.join(args[1:])}\n".encode())
    # Criado pelo WMI, o processo nasce fora da arvore (e de qualquer Job Object) do terminal: fechar a janela
    # do painel nao derruba o lote.
    linha = 'cmd /d /c "' + " ".join(f'"{a}"' for a in args) + f' >> "{STDOUT_LOG}" 2>&1"'
    esc = lambda s: s.replace("'", "''")
    ok, _ = _ps("$si=New-CimInstance -ClassName Win32_ProcessStartup -ClientOnly -Property @{ShowWindow=[uint16]0};"
                "$r=Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments "
                f"@{{CommandLine='{esc(linha)}';CurrentDirectory='{esc(str(HERE))}';ProcessStartupInformation=$si}};"
                "if($r.ReturnValue -ne 0){exit 1}")
    if ok:
        return True
    try:  # plano B: processo filho destacado
        with open(STDOUT_LOG, "ab") as log:
            subprocess.Popen(args, cwd=str(HERE), stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                             creationflags=0x00000008 | 0x00000200 | 0x08000000, close_fds=True)
        return True
    except OSError:
        return False


def ajustar_workers(prefs):
    cfg = ler_json(M.CFG_FILE, {}) or {}
    n = prefs["workers"]
    cfg["max_workers"] = n
    cfg["min_workers"] = n if prefs["modo"] == "fixo" else max(1, n // 2)
    M.escrever_json(M.CFG_FILE, cfg)


def pedir_parada(modo):
    M.OUT.mkdir(parents=True, exist_ok=True)
    M.PARAR.write_text(modo, encoding="utf-8")


# ---------------------------------------------------------------------------------------- boot e atalhos

def _ps(script):
    r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", script],
                       capture_output=True, text=True, creationflags=0x08000000)
    return r.returncode == 0, (r.stderr or r.stdout).strip()


def escrever_launcher():
    LAUNCHER.write_text(
        "@echo off\r\n"
        "rem Abre o painel do lote Maven do Bugs.jar (gerado por painel.py --instalar)\r\n"
        f'cd /d "{HERE}"\r\n'
        "where wt >nul 2>nul\r\n"
        f'if %errorlevel%==0 (start "" wt -w new --title "Lote Bugs.jar" "{sys.executable}" "{HERE / "painel.py"}" %*'
        f') else (start "Lote Bugs.jar" "{sys.executable}" "{HERE / "painel.py"}" %*)\r\n',
        encoding="ascii")


def criar_atalho(destino, auto=False):
    escrever_launcher()
    destino.parent.mkdir(parents=True, exist_ok=True)
    esc = lambda s: str(s).replace("'", "''")
    return _ps(
        "$s=(New-Object -ComObject WScript.Shell).CreateShortcut('" + esc(destino) + "');"
        "$s.TargetPath='" + esc(LAUNCHER) + "';"
        "$s.Arguments='" + ("--auto" if auto else "") + "';"
        "$s.WorkingDirectory='" + esc(HERE) + "';"
        "$s.WindowStyle=7;"
        "$s.IconLocation='%SystemRoot%\\System32\\imageres.dll,144';"
        "$s.Description='Lote Maven do Bugs.jar';$s.Save()")


def boot_ativo():
    return STARTUP.exists()


def alternar_boot():
    if boot_ativo():
        STARTUP.unlink()
        return True, "removido da inicializacao do Windows"
    ok, msg = criar_atalho(STARTUP, auto=True)
    return ok, ("abre e retoma o lote ao entrar no Windows" if ok else "falhou: " + msg[:120])


def instalar():
    for pasta in (Path(os.environ["USERPROFILE"]) / "Desktop",
                  Path(os.environ["APPDATA"]) / r"Microsoft\Windows\Start Menu\Programs"):
        ok, msg = criar_atalho(pasta / NOME_ATALHO)
        print(("ok    " if ok else "falha ") + str(pasta / NOME_ATALHO) + ("" if ok else "  " + msg))
    print(f"launcher: {LAUNCHER}")


# ------------------------------------------------------------------------------------------------- dados

class Dados:
    """Inventario + resultados (relidos em segundo plano) e estimativas por projeto."""

    def __init__(self):
        self.inv = M.ler_inventario()
        self.res = {}
        self.mtimes = {}
        self.lock = threading.Lock()
        self.pronto = threading.Event()
        threading.Thread(target=self._loop, daemon=True).start()

    def _loop(self):
        while True:
            try:
                self._ler()
            except Exception:
                pass
            self.pronto.set()
            time.sleep(15)

    def _ler(self):
        novo = {}
        for j in self.inv:
            rj = M.OUT / j["projeto"] / j["bug"] / "result.json"
            try:
                mt = rj.stat().st_mtime
            except OSError:
                continue
            k = (j["projeto"], j["bug"])
            if self.mtimes.get(k) == mt and k in self.res:
                novo[k] = self.res[k]
                continue
            r = ler_json(rj)
            if r:
                novo[k] = r
                self.mtimes[k] = mt
        with self.lock:
            self.res = novo

    def resumo(self, projetos):
        """Por projeto: pendentes, feitos, ok, falhas, tempo estimado restante, perfil (GB, nucleos)."""
        with self.lock:
            res = dict(self.res)
        out = {}
        glob_fat = []
        for p in M.PROJETOS:
            bs = [j for j in self.inv if j["projeto"] == p]
            rs = [res[(p, j["bug"])] for j in bs if (p, j["bug"]) in res]
            pend = [j for j in bs if (p, j["bug"]) not in res and not j.get("anterior")]
            c = collections.Counter(r.get("status") for r in rs)
            fat = [r["segundos"] / j["ref"]["segundos"] for j in bs if (p, j["bug"]) in res
                   for r in [res[(p, j["bug"])]] if r.get("segundos") and (j.get("ref") or {}).get("segundos")]
            glob_fat += fat
            reais = [r["segundos"] for r in rs if r.get("segundos")]
            ram = [r["ram_pico_mb"] / 1024 for r in rs if r.get("ram_pico_mb")]
            cpu = [r["cpu_s"] / r["segundos"] for r in rs if r.get("cpu_s") and r.get("segundos")]
            g, n = PERFIL_PADRAO.get(p, (1.8, 1.2))
            out[p] = {
                "total": len(bs), "antes": sum(1 for j in bs if j.get("anterior") and (p, j["bug"]) not in res),
                "feitos": len(rs), "ok": c["ok"], "falha": c["falha_build"], "timeout": c["timeout"] + c["travado"],
                "pend": pend, "fator": statistics.median(fat) if len(fat) >= 3 else None,
                "mediana_s": statistics.median(reais) if reais else None,
                "gb": statistics.median(ram) if len(ram) >= 3 else g, "gb_medido": len(ram) >= 3,
                "nucleos": statistics.median(cpu) if len(cpu) >= 3 else n,
            }
        fg = statistics.median(glob_fat) if len(glob_fat) >= 3 else 1.5
        for p, d in out.items():
            f = d["fator"] or fg
            d["seg_rest"] = sum(((j.get("ref") or {}).get("segundos") or d["mediana_s"] or 300) * f
                                for j in d["pend"])
        return out

    @staticmethod
    def estimar(resumo, projetos, n):
        """Mistura esperada = proporcional ao tempo restante de cada projeto (como a fila do mvnlote)."""
        sel = {p: d for p, d in resumo.items() if p in projetos and d["pend"]}
        tot = sum(d["seg_rest"] for d in sel.values())
        if not tot:
            return {"gb": 0, "nucleos": 0, "eta_s": 0, "bugs": 0, "gb_w": 0, "nuc_w": 0}
        gb_w = sum(d["gb"] * d["seg_rest"] for d in sel.values()) / tot
        nuc_w = sum(d["nucleos"] * d["seg_rest"] for d in sel.values()) / tot
        # Acima do numero de threads da CPU os bugs so dividem a CPU entre si: o paralelismo efetivo satura.
        efetivo = min(n, NCPU / max(nuc_w, 0.3))
        return {"gb": n * gb_w + 0.2, "nucleos": n * nuc_w, "eta_s": tot / max(efetivo, 1e-9),
                "bugs": sum(len(d["pend"]) for d in sel.values()), "gb_w": gb_w, "nuc_w": nuc_w}

    @staticmethod
    def recomendar(est, ram_disp):
        if not est["gb_w"]:
            return 1, ""
        por_ram = int((ram_disp - RESERVA_GB) / est["gb_w"])
        por_cpu = int(NCPU * 0.9 / max(est["nuc_w"], 0.3))
        n = max(1, min(por_ram, por_cpu, 24))
        return n, ("RAM" if por_ram <= por_cpu else "CPU")


RE_GOAL = re.compile(r"^\[INFO\] --- (?:maven-)?([\w.\-]+?)(?:-maven)?(?:-plugin)?:[\w.\-]+:([\w\-]+)"
                     r"(?: \([^)]*\))? @ ([\w.\-]+) ---")
RE_RUN = re.compile(r"^(?:\[INFO\] )?Running ([\w.$]+)")
RE_LINHA = re.compile(r"^\[(\d\d:\d\d:\d\d)\] (\d+)/(\d+) (\S+)\s+(\S+)\s+(\S+)\s+(\d+)s (jdk\S+) T=(\d+) "
                      r"F=(\d+)\+(\d+)( ref=\S+)?(?: \[(\w+)\])?")
VERBO = {"compile": "compilando", "testCompile": "compilando testes", "test": "testando",
         "resources": "preparando", "testResources": "preparando", "process-resources": "preparando"}


def fase(projeto, bug, t0):
    """O que o Maven de um bug esta fazendo agora, pelo fim do maven.log."""
    od = M.OUT / projeto / bug
    try:
        with open(od / "maven.log", "rb") as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - 24000))
            cauda = f.read().decode("utf-8", "replace").splitlines()
    except OSError:
        return "checkout", ""
    jdk = ""
    for anterior, atual in (("7", " jdk6"), ("8", " jdk7")):  # degrau da escada em que o bug esta
        f = od / f"maven.jdk{anterior}.log.gz"
        if f.exists() and f.stat().st_mtime >= (t0 or 0):
            jdk = atual
            break
    classe = ""
    for l in reversed(cauda):
        m = RE_RUN.match(l)
        if m and not classe:
            classe = m.group(1).rsplit(".", 1)[-1]
        g = RE_GOAL.match(l)
        if g:
            plugin, goal, mod = g.groups()
            v = VERBO.get(goal, goal)
            if goal == "test" and classe:
                return f"testando {mod}", classe + jdk
            return f"{v} {mod}", (plugin if v == goal else "") + jdk
    return ("resolvendo dependencias" if cauda else "iniciando"), jdk


def recentes(n):
    try:
        with open(M.LOTE_LOG, "rb") as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - 8000))
            ls = f.read().decode("utf-8", "replace").splitlines()[1:]
    except OSError:
        return []
    out = []
    for l in reversed(ls):
        m = RE_LINHA.match(l)
        if m:
            out.append(m.groups())
        if len(out) >= n:
            break
    return out


# ------------------------------------------------------------------------------------------------- painel

class Painel:
    def __init__(self, auto=False):
        self.prefs = {"workers": 3, "modo": "adaptativo", "projetos": list(M.PROJETOS), "jdk": "8"}
        self.prefs.update(ler_json(PREFS, {}) or {})
        self.dados = Dados()
        self.cpu = M.Cpu()
        self.cpu_v = 0.0
        self.t_cpu = 0
        self.msg, self.t_msg = "", 0
        self.confirmar_k = 0
        self.auto = auto
        self.t_ini = time.time()
        self.resumo_cache, self.t_resumo = None, 0

    def salvar(self):
        try:
            M.escrever_json(PREFS, self.prefs)
        except OSError:
            pass

    def aviso(self, m):
        self.msg, self.t_msg = m, time.time()

    def resumo(self):
        if not self.resumo_cache or time.time() - self.t_resumo > 5:
            self.resumo_cache, self.t_resumo = self.dados.resumo(self.prefs["projetos"]), time.time()
        return self.resumo_cache

    # -------------------------------------------------------------------- telas
    def cabecalho(self, w, rodando, estado, t):
        spin = SPIN[int(t * 8) % len(SPIN)] if rodando else ESTRELA
        dir_ = [(BOLA + " ", "ok"), ("rodando ha " + dur(time.time() - estado_t0(estado)), "")] if rodando \
            else [(BOLA + " ", "dim"), ("parado", "dim")]
        esq = L((f" {spin} ", "lar b"), ("Bugs.jar", "b"), (" · lote Maven puro", "dim"))
        pad = max(1, w - esq.largura() - sum(len(x) for x, _ in dir_) - 1)
        return [esq.add(" " * pad).add(*dir_[0]).add(*dir_[1]), L((" " + "─" * (w - 2), "dim2"))]

    def progresso(self, res, w):
        tot = sum(d["total"] for d in res.values())
        feitos = sum(d["feitos"] + d["antes"] for d in res.values())
        ok = sum(d["ok"] for d in res.values())
        fb = sum(d["falha"] for d in res.values())
        to = sum(d["timeout"] for d in res.values())
        n = max(10, min(36, w - 74))
        return L(("  Progresso  ", "dim"), *barra(feitos / max(tot, 1), n),
                 f"  {feitos}/{tot}  {100 * feitos / max(tot, 1):.0f}%   ", (f"ok {ok}", "ok"), (" · ", "dim"),
                 (f"falha {fb}", "err"), (" · ", "dim"), (f"timeout {to}", "warn"),
                 (f"   (antes {sum(d['antes'] for d in res.values())})", "dim"))

    def medidores(self, est, n, w, ao_vivo):
        tot, livre = memoria_gb()
        nb = max(10, min(30, w - 62))
        linhas = []
        if ao_vivo:
            usado = tot - livre
            linhas.append(L(("  RAM       ", "dim"), *barra(usado / tot, nb, "err" if livre < 1.5 else "azul"),
                            f"  {usado:.1f} / {tot:.0f} GB", (f"   livre {livre:.1f} GB", "dim")))
            linhas.append(L(("  CPU       ", "dim"), *barra(self.cpu_v / 100, nb, "azul"),
                            f"  {self.cpu_v:.0f}%", (f"   {NCPU} threads", "dim")))
        else:
            # o que ja esta em uso por outros programas + o estimado para o lote
            outros = tot - livre
            frac = (outros + est["gb"]) / tot
            cor = "err" if est["gb"] > livre - 0.5 else ("warn" if est["gb"] > livre - RESERVA_GB else "ok")
            a = min(nb, round(nb * outros / tot))
            b = min(nb - a, max(0, round(nb * frac) - a))
            # cinza = ja usado por outros programas; colorido = estimado para o lote
            linhas.append(L(("  RAM est.  ", "dim"), (CHEIO * a, "dim"), (CHEIO * b, cor), (VAZIO * (nb - a - b), "dim2"),
                            f"  ~{est['gb']:.1f} GB", (f"  ({est['gb_w']:.1f} GB/worker)", "dim"),
                            (f"   livre agora {livre:.1f} de {tot:.0f} GB", "dim"),
                            ("  excede a RAM livre" if est["gb"] > livre else "", "err")))
            pct = min(100.0, 100 * est["nucleos"] / NCPU)
            linhas.append(L(("  CPU est.  ", "dim"), *barra(pct / 100, nb, "warn" if pct >= 95 else "ok"),
                            f"  ~{pct:.0f}%", (f"  (~{est['nucleos']:.1f} de {NCPU} threads)", "dim")))
        return linhas

    def tela_config(self, w, h, t):
        res = self.resumo()
        pr = self.prefs
        est = Dados.estimar(res, pr["projetos"], pr["workers"])
        rec, lim = Dados.recomendar(Dados.estimar(res, pr["projetos"], 1), memoria_gb()[1])
        ls = self.cabecalho(w, False, None, t) + [L(), self.progresso(res, w), L()]
        ls.append(L(("  Projetos              pendentes   feitos     ok   falha   GB/bug   est.", "dim")))
        for i, p in enumerate(M.PROJETOS, 1):
            d = res[p]
            on = p in pr["projetos"]
            ls.append(L(("  [" + ("x" if on else " ") + "] ", "lar" if on else "dim"), (f"{i} ", "dim"),
                        (f"{p:<17}", "" if on else "dim"), (f"{len(d['pend']):>8}", "b" if on else "dim"),
                        (f"{d['feitos']:>9}", "dim"), (f"{d['ok']:>7}", "ok"), (f"{d['falha']:>8}", "err"),
                        (f"{d['gb']:>8.1f}" + ("" if d["gb_medido"] else "*"), "dim"),
                        (f"{horas(d['seg_rest']):>9}", "dim")))
        ls.append(L())
        ls.append(L(("  Workers   ", "dim"), (ESQ + " ", "lar"), (f"{pr['workers']:>2}", "b"), (" " + DIR, "lar"),
                    f"   {pr['modo']}", (f"   recomendado {rec}" + (f" (limite: {'RAM livre agora' if lim == 'RAM' else 'CPU'})" if lim else ""), "dim")))
        ls += self.medidores(est, pr["workers"], w, False)
        ls.append(L(("  ETA       ", "dim"), (f"~{horas(est['eta_s'])}", "b"),
                    (f"   {est['bugs']} bugs pendentes nos projetos marcados", "dim")))
        ls.append(L(("  JDK       ", "dim"), "8, com escada 8 -> 7 -> 6 na falha de compilacao" if pr["jdk"] == "8"
                    else "7 (Maven em 8, javac e testes em 7; escada 7 -> 6)"))
        ls.append(L(("  Boot      ", "dim"), ("ativo: abre e retoma o lote ao entrar no Windows", "ok")
                    if boot_ativo() else ("desligado", "dim")))
        ls.append(L())
        ls.append(L(("  * estimativa inicial; vira medida real (pico do Job Object) apos 3 bugs do projeto", "dim")))
        return ls, [("enter", "iniciar"), ("←→", "workers"), ("m", "modo"), ("1-8", "projetos"), ("a", "todos"),
                    ("j", "jdk"), ("b", "boot"), ("r", "relatorio"), ("q", "sair")]

    def tela_rodando(self, w, h, t, estado):
        res = self.resumo()
        e = estado or {}
        ls = self.cabecalho(w, True, e, t) + [L(), self.progresso(res, w)]
        pr = self.prefs
        est = Dados.estimar(res, pr["projetos"], max(len(e.get("rodando", [])), e.get("workers_max") or pr["workers"]))
        ls.append(L(("  ETA       ", "dim"), (f"~{horas(est['eta_s'])}", "b"),
                    (f"   {e.get('pendentes', est['bugs'])} na fila · {e.get('feitos', 0)} feitos nesta rodada", "dim"),
                    (f" · fator vs referencia {e.get('fator_tempo_vs_ref')}" if e.get("fator_tempo_vs_ref") else "",
                     "dim")))
        ls += self.medidores(est, 0, w, True)
        mx = e.get("workers_max") or pr["workers"]
        ls.append(L(("  Workers   ", "dim"), (ESQ + " ", "lar"), (f"{pr['workers']:>2}", "b"), (" " + DIR, "lar"),
                    f"   {pr['modo']}", (f"   ativos {len(e.get('rodando', []))} de {mx}", "dim")))
        ls.append(L())
        agora_ = time.time()
        rod = e.get("rodando", [])
        for i, r in enumerate(rod):
            t0 = r.get("t0") or (agora_ - r.get("ha_s", 0))
            el = agora_ - t0
            verbo, det = fase(r["projeto"], r["bug"], t0)
            frame = SPIN[int(t * 8 + i * 3) % len(SPIN)]
            lim = r.get("limite_s") or 1
            cor_t = "err" if el > 0.8 * lim else ("warn" if el > 0.5 * lim else "dim")
            ls.append(L((f"  {frame} ", "lar"), (f"{r['projeto']:<15}", "b"),
                        (r["bug"].replace("bugs-dot-jar_", "")[:26].ljust(27), "")))
            mem = f" · pico {r['pico_mb'] / 1024:.1f} GB" if r.get("pico_mb") else ""
            ls.append(L(("    " + RAMO + " ", "dim"), *brilho(verbo + "…", t + i * 0.7),
                        (f" {det}" if det else "", "dim"),
                        (f"  ({dur(el)} / {dur(lim)}{mem})", cor_t)))
        livres = max(0, mx - len(rod))
        if livres and (e.get("pendentes") or 0) > 0:
            ls.append(L(("  · ", "dim2"), (f"{livres} vaga(s) aguardando CPU/RAM livre para admitir mais um bug",
                                            "dim")))
        ls.append(L())
        sobra = h - len(ls) - 4
        if sobra > 2:
            ls.append(L(("  Recentes", "dim")))
            for g in recentes(sobra - 1):
                hora, _, _, st, proj, bug, secs, jdk, tt, f1, f2, ref, causa = g
                cor = {"ok": "ok", "falha_build": "err", "timeout": "warn", "travado": "warn"}.get(st, "dim")
                ls.append(L(("  " + RAMO + " ", "dim"), (BOLA + " ", cor), (f"{st:<12}", cor),
                            (f"{proj:<15}", "dim"), f"{bug[:26]:<27}", (f"{dur(int(secs)):>7} {jdk}", "dim"),
                            (f"  T={tt} F={int(f1) + int(f2)}", "dim"),
                            ((ref or "").replace(" ref=", "  ref="), "ok" if ref and "ok" in ref else "warn"),
                            (f"  [{causa}]" if causa else "", "err"), (f"  {hora}", "dim2")))
        k = "k de novo p/ confirmar" if time.time() - self.confirmar_k < 3 else "parar agora"
        return ls, [("←→", "workers"), ("m", "modo"), ("p", "parar apos os atuais"), ("k", k),
                    ("r", "relatorio"), ("q", "fechar (lote continua)")]

    # -------------------------------------------------------------------- laco
    def desenhar(self, rodando, estado):
        w, h = os.get_terminal_size()
        w = max(40, w)
        t = time.time()
        if t - self.t_cpu > 1:
            self.cpu_v = self.cpu.pct()
            self.t_cpu = t
        ls, atalhos = (self.tela_rodando(w, h, t, estado) if rodando else self.tela_config(w, h, t))
        ls = ls[: max(1, h - 3)]
        while len(ls) < h - 3:
            ls.append(L())
        msg = self.msg if time.time() - self.t_msg < 6 else ""
        ls.append(L(("  " + msg, "lar")) if msg else L())
        ls.append(L((" " + "─" * (w - 2), "dim2")))
        rod = L(" ")
        for i, (k, v) in enumerate(atalhos):
            rod.add(k, "b").add(" " + v, "dim").add(" · " if i < len(atalhos) - 1 else "", "dim2")
        ls.append(rod)
        sys.stdout.write("\x1b[H" + "\n".join(x.render(w - 1) + "\x1b[K" for x in ls) + "\x1b[J")
        sys.stdout.flush()

    def tecla(self):
        if not msvcrt.kbhit():
            return None
        c = msvcrt.getwch()
        if c in ("\x00", "\xe0"):
            return {"K": "esq", "M": "dir", "H": "cima", "P": "baixo"}.get(msvcrt.getwch())
        return c.lower() if c not in ("\r", "\x1b") else {"\r": "enter", "\x1b": "esc"}[c]

    def mudar_workers(self, d, rodando):
        self.prefs["workers"] = max(1, min(24, self.prefs["workers"] + d))
        self.salvar()
        if rodando:
            ajustar_workers(self.prefs)
            self.aviso(f"workers -> {self.prefs['workers']} (o lote aplica em ate 10 s; os bugs em curso continuam)")

    def tratar(self, k, rodando):
        if k is None:
            return True
        if k in ("esq", "-", "baixo"):
            self.mudar_workers(-1, rodando)
        elif k in ("dir", "+", "=", "cima"):
            self.mudar_workers(+1, rodando)
        elif k == "m":
            self.prefs["modo"] = "fixo" if self.prefs["modo"] == "adaptativo" else "adaptativo"
            self.salvar()
            if rodando:
                ajustar_workers(self.prefs)
            self.aviso("fixo: sempre N bugs em paralelo · adaptativo: comeca com N/2 e sobe ate N se CPU/RAM "
                       "permitirem" if self.prefs["modo"] == "adaptativo" else "fixo: sempre N bugs em paralelo")
        elif k == "r":
            self.aviso("gerando relatorio…")
            threading.Thread(target=lambda: (subprocess.run([sys.executable, str(HERE / "mvnlote.py"), "relatorio"],
                                                            capture_output=True, creationflags=0x08000000),
                                             self.aviso("relatorio: RESUMO.md, resultados.csv, resultados.jsonl")),
                             daemon=True).start()
        elif k in ("q", "esc"):
            return False
        elif rodando:
            if k == "p":
                pedir_parada("suave")
                self.aviso("parada pedida: termina os bugs em curso e sai")
            elif k == "k":
                if time.time() - self.confirmar_k < 3:
                    pedir_parada("agora")
                    self.aviso("parando agora: os bugs em curso serao refeitos na retomada")
                else:
                    self.confirmar_k = time.time()
        else:
            if k.isdigit() and 1 <= int(k) <= len(M.PROJETOS):
                p = M.PROJETOS[int(k) - 1]
                s = self.prefs["projetos"]
                s.remove(p) if p in s else s.append(p)
                self.salvar()
                self.t_resumo = 0
            elif k == "a":
                self.prefs["projetos"] = [] if len(self.prefs["projetos"]) == len(M.PROJETOS) else list(M.PROJETOS)
                self.salvar()
            elif k == "j":
                self.prefs["jdk"] = "7" if self.prefs["jdk"] == "8" else "8"
                self.salvar()
            elif k == "b":
                ok, m = alternar_boot()
                self.aviso(("boot: " if ok else "") + m)
            elif k == "enter":
                self.comecar()
        return True

    def comecar(self):
        if not self.prefs["projetos"]:
            return self.aviso("marque ao menos um projeto")
        if lote_pid():
            return self.aviso("ja ha um lote rodando")
        self.salvar()
        if iniciar_lote(self.prefs):
            self.aviso("lote iniciado em segundo plano (preparando worktrees…)")
            self.esperando = time.time()
        else:
            self.aviso("nao consegui iniciar o mvnlote.py")

    def rodar(self):
        self.esperando = 0
        self.dados.pronto.wait(timeout=20)
        if self.auto and not lote_pid():
            pend = sum(len(d["pend"]) for p, d in self.resumo().items() if p in self.prefs["projetos"])
            if pend:
                self.comecar()
        ultimo_pid = None
        while True:
            pid = lote_pid()
            estado = ler_json(M.ESTADO) if pid else None
            if estado and estado.get("pid") != pid:
                estado = None  # estado de uma rodada antiga
            rodando = bool(pid)
            if ultimo_pid and not pid:
                self.aviso("o lote terminou ou foi parado · veja o RESUMO.md")
                self.t_resumo = 0
            if pid:
                self.esperando = 0
            elif self.esperando and time.time() - self.esperando > 60:
                self.esperando = 0
                self.aviso(f"o lote nao subiu; veja {STDOUT_LOG}")
            ultimo_pid = pid
            self.desenhar(rodando or bool(self.esperando), estado)
            for _ in range(3):
                if not self.tratar(self.tecla(), rodando):
                    return
                time.sleep(0.04)


def estado_t0(e):
    try:
        return time.mktime(time.strptime(e["inicio"], "%Y-%m-%dT%H:%M:%S"))
    except Exception:
        return time.time()


def main():
    if "--instalar" in sys.argv:
        return instalar()
    if "-h" in sys.argv or "--help" in sys.argv:
        return print(__doc__)
    preparar_console()
    try:
        Painel(auto="--auto" in sys.argv).rodar()
    except KeyboardInterrupt:
        pass
    finally:
        restaurar_console()
    if lote_pid():
        print("O lote continua rodando em segundo plano. Reabra o painel para acompanhar.")


if __name__ == "__main__":
    main()
