# -*- coding: utf-8 -*-
"""mvnlote - executa `mvn test` puro, em lotes paralelos, sobre os bugs do Bugs.jar.

Comandos:
  inventario   le os branches (git) e grava out/_bugs.jsonl: modulos do patch, referencia do dataset, ja testados
  rodar        executa a fila (retomavel: bug com result.json e pulado)
  status       mostra o andamento
  relatorio    grava RESUMO.md, resultados.csv e resultados.jsonl
  parar        pede parada (termina os bugs em curso; --agora mata tudo)
  limpar       remove os worktrees de trabalho

So usa a biblioteca padrao do Python (Windows).
"""
import argparse
import collections
import csv
import ctypes
import datetime as dt
import gzip
import json
import os
import posixpath
import re
import shutil
import stat
import subprocess
import sys
import threading
import time
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
OUT = HERE / "out"
CFG_FILE = HERE / "config.json"
INV = OUT / "_bugs.jsonl"
ESTADO = OUT / "_estado.json"
LOCK = OUT / "_lock"
PARAR = OUT / "_PARAR"
LOTE_LOG = OUT / "_lote.log"

PROJETOS = ["accumulo", "camel", "commons-math", "flink", "jackrabbit-oak", "logging-log4j2", "maven", "wicket"]

CFG_PADRAO = {
    "work": r"E:\bjm",
    "maven_home": r"C:\apache-maven",
    "jdks": {
        "8": r"C:\Program Files\Eclipse Adoptium\jdk-8.0.504.1-hotspot",
        "7": str(REPO / r"relatorios_cobertura\_tools\jdks\zulu7.56.0.11-ca-jdk7.0.352-win_x64"),
        "6": str(REPO / r"relatorios_cobertura\_tools\jdks\zulu6.22.0.3-jdk6.0.119-win_x64"),
        "11": r"C:\Program Files\Java\jdk-11.0.32.1",
    },
    "jdk_padrao": "8",
    # JVM do Maven (nao afeta a JVM dos testes): heap limitado e GC serial para caber muitos Mavens em paralelo.
    "maven_jvm": ["-Xmx1536m", "-XX:+UseSerialGC", "-XX:TieredStopAtLevel=1"],
    # Normaliza o ambiente para o da referencia do dataset (Linux en_US/UTF-8); vale para Maven, javac e testes.
    "java_tool_options": "-Dfile.encoding=UTF-8 -Duser.language=en -Duser.country=US",
    # Verificacoes que nao sao compilacao nem teste (e que quebram por causa da pasta .bugs-dot-jar ou do Maven atual).
    "flags": [
        "-Dmaven.test.failure.ignore=true",
        "-Drat.skip=true", "-Dcheckstyle.skip=true", "-Denforcer.skip=true", "-Dlicense.skip=true",
        "-Danimal.sniffer.skip=true", "-Dfindbugs.skip=true", "-Dpmd.skip=true", "-Dcpd.skip=true",
        "-Dmaven.javadoc.skip=true",
    ],
    "min_workers": 4,
    "max_workers": 10,
    "cpu_alvo": 85,            # so admite outro bug se a CPU media estiver abaixo disto (%)
    "ram_livre_min_gb": 2.5,   # ... e se houver esta RAM livre
    "disco_livre_min_gb": 10,
    "intervalo_admissao_s": 20,
    "timeout_fator": 4,        # limite = tempo de referencia * fator + 600 s, entre timeout_min_s e timeout_max_s
    "timeout_min_s": 900,
    "timeout_max_s": 5400,
    "sem_saida_s": 900,        # mata se o log ficar parado por este tempo
    "anteriores": {
        "catalogo": str(REPO / r"matrizes_consolidadas\catalogo_bugs.jsonl"),
        "maven_puro": r"E:\bugsjar-maven-puro",
    },
}

GITC = ["-c", "core.autocrlf=false", "-c", "core.eol=lf", "-c", "core.longpaths=true",
        "-c", "advice.detachedHead=false", "-c", "gc.auto=0", "-c", "core.fscache=true"]


def carregar_cfg():
    cfg = json.loads(json.dumps(CFG_PADRAO))
    if CFG_FILE.exists():
        user = json.loads(CFG_FILE.read_text(encoding="utf-8"))
        for k, v in user.items():
            if isinstance(v, dict) and isinstance(cfg.get(k), dict):
                cfg[k].update(v)
            else:
                cfg[k] = v
    return cfg


def agora():
    return dt.datetime.now().strftime("%Y-%m-%dT%H:%M:%S")


def escrever_json(path, obj):
    tmp = Path(str(path) + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")
    # No Windows o replace falha enquanto outro processo (o painel, o antivirus) esta lendo o destino.
    for i in range(50):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            time.sleep(0.05 + 0.02 * i)
    os.replace(tmp, path)


def git(repo, *args, timeout=1800):
    r = subprocess.run(["git", *GITC, "-C", str(repo), *args], capture_output=True, timeout=timeout)
    return r.returncode, r.stdout.decode("utf-8", "replace"), r.stderr.decode("utf-8", "replace")


def _rm_onexc(func, path, exc):
    try:
        os.chmod(path, stat.S_IWRITE)
        func(path)
    except Exception:
        pass


def rmtree(path):
    p = str(path)
    if not os.path.exists(p):
        return
    shutil.rmtree("\\\\?\\" + os.path.abspath(p), onexc=_rm_onexc)


# ----------------------------------------------------------------------------------------------- inventario

class GitCat:
    """`git cat-file --batch` persistente: le milhares de blobs sem abrir um processo por arquivo."""

    def __init__(self, repo):
        self.p = subprocess.Popen(["git", "-C", str(repo), "cat-file", "--batch"],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def get(self, spec):
        self.p.stdin.write(spec.encode("utf-8") + b"\n")
        self.p.stdin.flush()
        hdr = self.p.stdout.readline().split()
        if len(hdr) < 3 or hdr[-1] == b"missing":
            return None
        data = self.p.stdout.read(int(hdr[2]))
        self.p.stdout.read(1)
        return data

    def close(self):
        try:
            self.p.stdin.close()
            self.p.wait(timeout=10)
        except Exception:
            self.p.kill()


RE_TOT = re.compile(r"^(?:\[\w+\]\s+)?Tests run: (\d+), Failures: (\d+), Errors: (\d+), Skipped: (\d+)\s*$", re.M)
RE_METODO = re.compile(r"^(?:\[\w+\]\s+)?(.+?)\(([\w.$]+)\)\s+Time elapsed: [\d.,]+ s(?:ec)?\s+<<< (?:FAILURE|ERROR)!", re.M)
RE_METODO2 = re.compile(r"^(?:\[\w+\]\s+)?([\w.$]+)\.([^\s.(]+)\s+Time elapsed: [\d.,]+ s(?:ec)?\s+<<< (?:FAILURE|ERROR)!", re.M)
RE_SECAO = re.compile(r"^\s*(?:\[\w+\]\s+)?(?:Failed tests:|Tests in error:)?\s*([^\s(:][^(:]*?)\(([\w.$]+)\)")
RE_RUNNING = re.compile(r"^(?:\[\w+\]\s+)?Running ([\w.$]+)\s*$")
RE_CLASSE_FALHA = re.compile(r"^(?:\[\w+\]\s+)?Tests run: .*<<< (?:FAILURE|ERROR)!(?: - in ([\w.$]+))?")
RE_TEMPO = re.compile(r"Total time: +([\d:.,]+) ?(min|s|h)?")


def segundos_total(texto):
    m = RE_TEMPO.findall(texto)
    if not m:
        return None
    v, u = m[-1]
    v = v.replace(",", ".")
    try:
        if ":" in v:
            a = [float(x) for x in v.split(":")]
            if u == "h":
                return a[0] * 3600 + a[1] * 60
            return a[-1] + a[-2] * 60 + (a[-3] * 3600 if len(a) > 2 else 0)
        return float(v)
    except ValueError:
        return None


def falhando_no_log(texto):
    """Testes que falharam segundo um log do Surefire (varios formatos, do 2.3 ao 2.2x).
    Devolve (metodos 'Classe#metodo', classes)."""
    met = {f"{c}#{m.strip()}" for m, c in RE_METODO.findall(texto)}
    met |= {f"{c}#{m}" for c, m in RE_METODO2.findall(texto)}
    classes = set()
    atual, secao = None, False
    for l in texto.splitlines():
        r = RE_RUNNING.match(l)
        if r:
            atual = r.group(1)
            continue
        cf = RE_CLASSE_FALHA.match(l)
        if cf:
            if cf.group(1) or atual:
                classes.add(cf.group(1) or atual)
            continue
        if "Failed tests:" in l or "Tests in error:" in l:
            secao = True
        elif secao and re.match(r"^(?:\[\w+\]\s+)?Tests run:", l):
            secao = False
        if secao:
            s = RE_SECAO.match(l)
            if s:
                met.add(f"{s.group(2)}#{s.group(1).strip()}")
    limpos = set()
    for t in met:
        c, m = t.split("#", 1)
        limpos.add(f"{c}#{m[len(c) + 1:] if m.startswith(c + '.') else m}")
    classes |= {t.split("#")[0] for t in limpos}
    return sorted(limpos), sorted(classes)


def parse_ref(texto):
    tot = RE_TOT.findall(texto)
    d = {"segundos": segundos_total(texto)}
    if tot:
        a = [sum(int(x[i]) for x in tot) for i in range(4)]
        d.update(testes=a[0], falhas=a[1], erros=a[2], pulados=a[3])
    d["falhando"], d["classes_falhando"] = falhando_no_log(texto)
    return d


def carregar_anteriores(cfg):
    """Bugs que ja tiveram os testes executados pelo Maven em rodadas antigas (para nao repetir)."""
    d = {}
    cat = Path(cfg["anteriores"].get("catalogo") or "")
    if cat.is_file():
        for l in cat.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(l)
            except ValueError:
                continue
            if (r.get("maven") or {}).get("sucesso"):
                d[(r["projeto"], r["bug"])] = "JFLP/pipeline"
    base = Path(cfg["anteriores"].get("maven_puro") or "")
    if base.is_dir():
        for p in PROJETOS:
            if not (base / p).is_dir():
                continue
            for b in os.listdir(base / p):
                s = base / p / b / "summary.txt"
                try:
                    if "status=BUILD_SUCCESS" in s.read_text(encoding="utf-8", errors="replace"):
                        d[(p, b)] = "maven_puro_2026-11"
                except OSError:
                    pass
    return d


def cmd_inventario(cfg, args):
    OUT.mkdir(parents=True, exist_ok=True)
    ant = carregar_anteriores(cfg)
    linhas = []
    for p in PROJETOS:
        repo = REPO / p
        rc, o, e = git(repo, "for-each-ref", "--format=%(refname:short) %(objectname)", "refs/remotes/origin/")
        refs = [l.split() for l in o.splitlines() if l.startswith("origin/bugs-dot-jar_")]
        if not refs:
            print(f"[aviso] {p}: nenhum branch bugs-dot-jar_* ({e.strip()[:100]})")
            continue
        cat = GitCat(repo)
        for nome, sha in refs:
            bug = nome.split("/", 1)[1]
            patch = (cat.get(f"{sha}:.bugs-dot-jar/developer-patch.diff") or b"").decode("utf-8", "replace")
            arqs = sorted({m for m in re.findall(r"^\+\+\+ b/(\S+)", patch, re.M)} |
                          {m for m in re.findall(r"^--- a/(\S+)", patch, re.M)})
            _, o, _ = git(repo, "ls-tree", "-r", "--name-only", "-z", sha)
            caminhos = o.split("\0")
            poms = {posixpath.dirname(c) for c in caminhos if posixpath.basename(c) == "pom.xml"}

            def modulo_de(f):
                d = posixpath.dirname(f)
                while d and d not in poms:
                    d = posixpath.dirname(d)
                return d or "."

            mods_patch = {modulo_de(f) for f in arqs}
            ref = parse_ref((cat.get(f"{sha}:.bugs-dot-jar/test-results.txt") or b"").decode("utf-8", "replace"))
            # O teste que revela o bug pode morar em outro modulo (ex.: modulo de testes de integracao):
            # o alvo e a uniao dos modulos do patch com os modulos das classes de teste que falham na referencia.
            mods_teste = set()
            for cls in ref["classes_falhando"]:
                suf = "/" + cls.split("$")[0].replace(".", "/")
                achados = [c for c in caminhos if c.endswith((suf + ".java", suf + ".scala", suf + ".groovy"))]
                mods_teste |= {modulo_de(c) for c in achados}
            mods = mods_patch | mods_teste
            mods = ["."] if (not mods or "." in mods) else sorted(mods)
            linhas.append({
                "projeto": p, "bug": bug, "sha": sha, "modulos": mods,
                "modulos_patch": sorted(mods_patch), "modulos_teste": sorted(mods_teste),
                "patch_arquivos": arqs, "ref": ref, "anterior": ant.get((p, bug)),
            })
        cat.close()
        n = sum(1 for l in linhas if l["projeto"] == p)
        na = sum(1 for l in linhas if l["projeto"] == p and l["anterior"])
        print(f"{p:16s} {n:4d} bugs, {na:3d} ja testados")
    with open(INV, "w", encoding="utf-8", newline="\n") as f:
        for l in linhas:
            f.write(json.dumps(l, ensure_ascii=False) + "\n")
    print(f"total {len(linhas)} bugs -> {INV}")


def ler_inventario():
    if not INV.exists():
        sys.exit("Rode primeiro: python mvnlote.py inventario")
    return [json.loads(l) for l in INV.read_text(encoding="utf-8").splitlines() if l.strip()]


# ------------------------------------------------------------------------------------- processo (Job Object)

k32 = ctypes.WinDLL("kernel32", use_last_error=True) if os.name == "nt" else None


class _IOC(ctypes.Structure):
    _fields_ = [(n, ctypes.c_ulonglong) for n in ("a", "b", "c", "d", "e", "f")]


class _BASIC(ctypes.Structure):
    _fields_ = [("PerProcessUserTimeLimit", ctypes.c_longlong), ("PerJobUserTimeLimit", ctypes.c_longlong),
                ("LimitFlags", ctypes.c_uint32), ("MinimumWorkingSetSize", ctypes.c_size_t),
                ("MaximumWorkingSetSize", ctypes.c_size_t), ("ActiveProcessLimit", ctypes.c_uint32),
                ("Affinity", ctypes.c_size_t), ("PriorityClass", ctypes.c_uint32), ("SchedulingClass", ctypes.c_uint32)]


class _EXT(ctypes.Structure):
    _fields_ = [("BasicLimitInformation", _BASIC), ("IoInfo", _IOC), ("ProcessMemoryLimit", ctypes.c_size_t),
                ("JobMemoryLimit", ctypes.c_size_t), ("PeakProcessMemoryUsed", ctypes.c_size_t),
                ("PeakJobMemoryUsed", ctypes.c_size_t)]


class _MEM(ctypes.Structure):
    _fields_ = [("dwLength", ctypes.c_uint32), ("dwMemoryLoad", ctypes.c_uint32)] +                [(n, ctypes.c_uint64) for n in ("TotalPhys", "AvailPhys", "TotalPage", "AvailPage", "TotalVirt",
                                               "AvailVirt", "AvailExt")]


class _ACC(ctypes.Structure):  # JOBOBJECT_BASIC_ACCOUNTING_INFORMATION
    _fields_ = [("TotalUserTime", ctypes.c_longlong), ("TotalKernelTime", ctypes.c_longlong),
                ("ThisPeriodTotalUserTime", ctypes.c_longlong), ("ThisPeriodTotalKernelTime", ctypes.c_longlong),
                ("TotalPageFaultCount", ctypes.c_uint32), ("TotalProcesses", ctypes.c_uint32),
                ("ActiveProcesses", ctypes.c_uint32), ("TotalTerminatedProcesses", ctypes.c_uint32)]


def ram_livre_gb():
    m = _MEM()
    m.dwLength = ctypes.sizeof(m)
    k32.GlobalMemoryStatusEx(ctypes.byref(m))
    return m.AvailPhys / 2**30


class Cpu:
    """Uso de CPU do sistema (%) entre duas chamadas, via GetSystemTimes."""

    def __init__(self):
        self.ant = self._ler()

    @staticmethod
    def _ler():
        idle, kern, user = ctypes.c_uint64(), ctypes.c_uint64(), ctypes.c_uint64()
        k32.GetSystemTimes(ctypes.byref(idle), ctypes.byref(kern), ctypes.byref(user))
        return idle.value, kern.value + user.value  # o tempo de kernel inclui o ocioso

    def pct(self):
        i, t = self._ler()
        di, dt_ = i - self.ant[0], t - self.ant[1]
        self.ant = (i, t)
        return 100.0 * (1 - di / dt_) if dt_ > 0 else 0.0


if k32:
    k32.OpenProcess.restype = ctypes.c_void_p
    k32.OpenProcess.argtypes = [ctypes.c_uint32, ctypes.c_int, ctypes.c_uint32]
    k32.GetExitCodeProcess.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint32)]
    k32.CreateJobObjectW.restype = ctypes.c_void_p
    k32.CreateJobObjectW.argtypes = [ctypes.c_void_p, ctypes.c_wchar_p]
    k32.SetInformationJobObject.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_uint32]
    k32.AssignProcessToJobObject.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
    k32.TerminateJobObject.argtypes = [ctypes.c_void_p, ctypes.c_uint]
    k32.QueryInformationJobObject.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_uint32,
                                              ctypes.c_void_p]
    k32.CloseHandle.argtypes = [ctypes.c_void_p]


class Processo:
    """Processo dentro de um Job Object: matar o job mata a arvore inteira (Maven + JVMs de teste),
    e se o orquestrador morrer o Windows mata tudo sozinho (KILL_ON_JOB_CLOSE)."""

    def __init__(self, cmd, cwd, env, logf):
        self.pico_mb = self.cpu_s = None
        self.job = k32.CreateJobObjectW(None, None)
        info = _EXT()
        info.BasicLimitInformation.LimitFlags = 0x2000  # KILL_ON_JOB_CLOSE
        k32.SetInformationJobObject(self.job, 9, ctypes.byref(info), ctypes.sizeof(info))
        flags = 0x00004000 | 0x08000000 | 0x00000200  # BELOW_NORMAL | NO_WINDOW | NEW_PROCESS_GROUP
        self.p = subprocess.Popen(cmd, cwd=str(cwd), env=env, stdout=logf, stderr=subprocess.STDOUT,
                                  stdin=subprocess.DEVNULL, creationflags=flags)
        k32.AssignProcessToJobObject(self.job, int(self.p._handle))

    def poll(self):
        return self.p.poll()

    def medidas(self):
        """(pico de memoria do job em MB, tempo de CPU do job em s) - Maven + JVMs de teste."""
        job = self.job
        if not job:
            return None, None
        info = _EXT()
        acc = _ACC()
        mb = cpu = None
        if k32.QueryInformationJobObject(job, 9, ctypes.byref(info), ctypes.sizeof(info), None):
            mb = round(info.PeakJobMemoryUsed / 2**20)
        if k32.QueryInformationJobObject(job, 1, ctypes.byref(acc), ctypes.sizeof(acc), None):
            cpu = round((acc.TotalUserTime + acc.TotalKernelTime) / 1e7)
        return mb, cpu

    def matar(self):
        if self.job:
            self.pico_mb, self.cpu_s = self.medidas()
            k32.TerminateJobObject(self.job, 1)
            k32.CloseHandle(self.job)
            self.job = None
        try:
            self.p.wait(timeout=30)
        except Exception:
            pass


# ------------------------------------------------------------------------------------------------- analise

CAUSAS = [
    ("fora_do_reator", r"Could not find the selected project in the reactor"),
    ("lock", r"Could not acquire (?:write|read|exclusive|shared) lock|Could not acquire lock|"
             r"Could not open file channel|\.lock\b.*(?:AccessDenied|giving up)"),
    ("rede", r"Connection reset|Read timed out|[Cc]onnect timed out|Connection refused|Remote host terminated|"
             r"status code: (?:429|50\d)|UnknownHostException|handshake"),
    ("dependencia", r"Could not resolve dependencies|Could not find artifact|Non-resolvable parent POM|"
                    r"Failed to read artifact descriptor|Could not transfer artifact|"
                    r"or one of its dependencies could not be resolved|Failure to find|Unresolveable build extension"),
    ("jdk_incompativel", r"Unsupported major\.minor|Source option \d+ is no longer supported|"
                         r"Target option [\d.]+ is no longer supported|invalid (?:target|source) release|"
                         r"release version \d+ not supported|class file has wrong version|UnsupportedClassVersionError"),
    ("compilacao", r"COMPILATION ERROR|Compilation failure|maven-compiler-plugin"),
    ("exec_script", r"CreateProcess error=|Cannot run program|exec-maven-plugin|maven-antrun-plugin"),
    ("fork_teste", r"forked VM terminated|ForkedBooter|Error occurred in starting fork|The forked JVM|"
                   r"maven-surefire-plugin|There was a timeout or other error in the fork"),
    ("plugin_incompativel", r"A required class was missing|NoClassDefFoundError|NoSuchMethodError|AbstractMethodError|"
                            r"ClassNotFoundException|Unable to load the mojo|API incompatibility|"
                            r"PluginContainerException|Unable to parse configuration of mojo|"
                            r"Execution .* of goal .* failed"),
    ("memoria", r"OutOfMemoryError|GC overhead"),
    ("pom_invalido", r"Non-parseable POM|Malformed POM|Child module .* does not exist|"
                     r"The build could not read \d+ project|The project .* has \d+ error"),
]
RE_GOAL = re.compile(r"Failed to execute goal ([\w.\-]+:[\w.\-]+(?::[\w.\-]+)+)")
RE_MOD = re.compile(r"^\[INFO\] (.+?) \.{2,} ?(SUCCESS|FAILURE|SKIPPED)\b", re.M)


def analisar_log(texto):
    d = {}
    i = texto.rfind("BUILD FAILURE")
    cauda = texto[i:] if i >= 0 else "\n".join(texto.splitlines()[-200:])
    d["build"] = "SUCCESS" if "BUILD SUCCESS" in texto[-20000:] and i < 0 else ("FAILURE" if i >= 0 else None)
    if d["build"] != "SUCCESS":
        d["causa"] = next((n for n, rx in CAUSAS if re.search(rx, cauda)), "outra")
        g = RE_GOAL.search(cauda)
        if g:
            d["goal_falhou"] = g.group(1)
        d["falta_plexus"] = bool(re.search(r"org[/.]codehaus[/.]plexus[/.]util", cauda)
                                 and re.search(r"required class was missing|NoClassDefFoundError|ClassNotFound", cauda))
        errs = [l for l in cauda.splitlines() if l.startswith("[ERROR]") and len(l) > 10]
        if errs:
            d["primeiro_erro"] = next((l for l in errs if "Failed to execute" in l or "COMPILATION" in l
                                       or "Could not" in l or "Non-" in l), errs[0])[:500]
    mods = RE_MOD.findall(texto)
    if mods:
        c = collections.Counter(s for _, s in mods)
        d["reator"] = {k: c.get(k, 0) for k in ("SUCCESS", "FAILURE", "SKIPPED")}
    tot = RE_TOT.findall(texto)
    if tot:
        a = [sum(int(x[i]) for x in tot) for i in range(4)]
        d["testes_log"] = {"total": a[0], "falhas": a[1], "erros": a[2], "pulados": a[3]}
    return d


def coletar_surefire(wt):
    """Le target/surefire-reports/TEST-*.xml de todos os modulos. Devolve {modulo: [(classe, metodo, st, tempo)]}."""
    res = {}
    wt = str(wt)
    for raiz, dirs, _ in os.walk(wt):
        base = os.path.basename(raiz)
        if base == "target":
            sr = os.path.join(raiz, "surefire-reports")
            dirs[:] = []
            if not os.path.isdir(sr):
                continue
            mod = os.path.relpath(os.path.dirname(raiz), wt).replace("\\", "/")
            casos = res.setdefault(mod, [])
            for fn in os.listdir(sr):
                if not (fn.startswith("TEST-") and fn.endswith(".xml")):
                    continue
                try:
                    root = ET.parse(os.path.join(sr, fn)).getroot()
                except Exception:
                    continue
                suite = root.get("name") or fn[5:-4]
                for tc in root.iter("testcase"):
                    st = "P"
                    for ch in tc:
                        if ch.tag == "failure":
                            st = "F"
                        elif ch.tag == "error":
                            st = "E"
                        elif ch.tag == "skipped" and st == "P":
                            st = "S"
                    casos.append((tc.get("classname") or suite, tc.get("name") or "?", st, tc.get("time") or ""))
            continue
        dirs[:] = [x for x in dirs if x != ".git" and not (base == "src" and x in ("main", "test", "it", "site"))]
    return res


def contar(casos):
    c = collections.Counter(st for _, _, st, _ in casos)
    return {"total": len(casos), "falhas": c["F"], "erros": c["E"], "pulados": c["S"]}


def norm_teste(t):
    # "Classe#metodo" sem parametros/indices, para comparar com a referencia
    return re.sub(r"[\[(].*$", "", t)


# ------------------------------------------------------------------------------------------------ execucao

class Ambiente:
    def __init__(self, cfg, jdk):
        self.cfg = cfg
        self.jdk = jdk
        self.work = Path(cfg["work"])
        self.repo_local = self.work / "repo"
        mh = Path(cfg["maven_home"])
        cw = sorted((mh / "boot").glob("plexus-classworlds-*.jar"))
        if not cw:
            sys.exit(f"Maven nao encontrado em {mh}")
        self.maven_home = mh
        self.classworlds = cw[-1]
        core = sorted((mh / "lib").glob("maven-core-*.jar"))
        self.maven_versao = core[-1].stem.replace("maven-core-", "") if core else "?"
        # O Maven 3.9 exige Java 8+: com --jdk 7 o Maven roda no JDK 8 e javac/testes rodam no JDK 7.
        self.jdk_maven = Path(cfg["jdks"]["8" if jdk in ("7", "6") else jdk])
        self.jdk_alvo = Path(cfg["jdks"][jdk])
        for j in (self.jdk_maven, self.jdk_alvo):
            if not (j / "bin" / "java.exe").exists():
                sys.exit(f"JDK nao encontrado: {j}")
        # Escada de JDK: se a compilacao falhar no JDK 8 (javac 8 e mais estrito com genericos antigos),
        # o mesmo bug e refeito na hora com javac e testes no JDK 7.
        self.jdk7 = Path(cfg["jdks"].get("7", ""))
        self.jdk6 = Path(cfg["jdks"].get("6", ""))
        tem7 = (self.jdk7 / "bin" / "javac.exe").exists()
        tem6 = (self.jdk6 / "bin" / "javac.exe").exists()
        ligada = cfg.get("escada_jdk", True)
        # Proximo degrau da escada: 8 -> 7 -> 6. O javac 6 aceita inferencias de genericos que o 7 rejeita
        # (ex.: Wicket 1.4/1.5, ClassStreamHandler "incompatible types"), como no build original.
        self.degrau = {k: v for k, v in (("8", "7" if tem7 else ("6" if tem6 else None)),
                                         ("7", "6" if tem6 else None)) if v and ligada}
        self.escada = jdk in self.degrau
        self.git_locks = collections.defaultdict(threading.Lock)
        self.vivos = {}     # slot -> Processo em execucao (para o estado ao vivo)
        self.medidas = {}   # slot -> (pico_mb, cpu_s) do ultimo Maven
        self.ext_jar = self.compilar_extensao()

    def compilar_extensao(self):
        """Compila ext/src (extensao que so executa testes no modulo alvo) para <work>/ext/mvnlote-ext.jar."""
        src = HERE / "ext" / "src"
        java = src / "mvnlote" / "SoAlvo.java"
        jar = self.work / "ext" / "mvnlote-ext.jar"
        if jar.exists() and jar.stat().st_mtime >= java.stat().st_mtime:
            return jar
        cls = self.work / "ext" / "classes"
        rmtree(cls)
        cls.mkdir(parents=True)
        r = subprocess.run([str(Path(self.cfg["jdks"]["8"]) / "bin" / "javac.exe"), "-nowarn", "-source", "8",
                            "-target", "8", "-cp", str(self.maven_home / "lib" / "*"), "-d", str(cls), str(java)],
                           capture_output=True)
        if r.returncode != 0:
            sys.exit("Falha ao compilar a extensao: " + r.stderr.decode("utf-8", "replace"))
        with zipfile.ZipFile(jar, "w", zipfile.ZIP_DEFLATED) as z:
            z.write(src / "META-INF" / "plexus" / "components.xml", "META-INF/plexus/components.xml")
            for f in cls.rglob("*.class"):
                z.write(f, f.relative_to(cls).as_posix())
        return jar

    def comando(self, wt, job, isolado=False, jdk=None, plexus=(), testes_no_maven=False):
        jdk = jdk or self.jdk
        # No Windows o antivirus segura por instantes os arquivos de trava recem-criados: o padrao do resolver
        # (5 tentativas x 50 ms) desiste cedo demais quando varios Mavens abrem a mesma trava.
        jvm = list(self.cfg["maven_jvm"]) + ["-Daether.named.file-lock.attempts=400",
                                              "-Daether.named.file-lock.sleepMillis=100"]
        jc = Path(wt) / ".mvn" / "jvm.config"
        if jc.is_file():
            jvm += jc.read_text(encoding="utf-8", errors="replace").split()
        cmd = [str(self.jdk_maven / "bin" / "java.exe"), *jvm,
               "-classpath", str(self.classworlds),
               f"-Dclassworlds.conf={self.maven_home / 'bin' / 'm2.conf'}",
               f"-Dmaven.home={self.maven_home}",
               f"-Dmaven.multiModuleProjectDirectory={wt}",
               "org.codehaus.plexus.classworlds.launcher.Launcher"]
        args = ["-B", "-ntp", "-V", "-Dstyle.color=never", "-s", str(HERE / "settings.xml"),
                f"-Dmaven.repo.local={self.repo_local}",
                # repositorio local compartilhado entre processos: travas por arquivo (Maven 3.9+)
                "-Daether.syncContext.named.factory=file-lock", "-Daether.syncContext.named.nameMapper=file-gav",
                "-Daether.syncContext.named.time=900",
                *self.cfg["flags"]]
        if jdk in ("7", "6"):
            javac = (self.jdk7 if jdk == "7" else self.jdk6) / "bin" / "javac.exe"
            # Testes no JDK 7 tambem no degrau 6: o .class (target 1.5/1.6) roda igual e o Surefire novo nao sobe
            # em Java 6.
            args += ["-Dmaven.compiler.fork=true", f"-Dmaven.compiler.executable={javac}", f"-Dmvnlote.javac={javac}"]
            if not testes_no_maven:
                args.append(f"-Djvm={self.jdk7 / 'bin' / 'java.exe'}")
        mods = job["modulos"]
        if mods != ["."]:
            if isolado:
                args += ["-f", str(Path(wt) / mods[0] / "pom.xml")]
            else:
                # -am compila o que o modulo precisa; a extensao impede que os testes desses outros modulos rodem
                args += ["-pl", ",".join(mods), "-am", "-Dmvnlote.alvo=" + ",".join(mods)]
        args.append(f"-Dmaven.ext.class.path={self.ext_jar}")
        if plexus:
            args.append("-Dmvnlote.plexusUtils=" + ",".join(plexus))
        args.append("test")
        return cmd + args, args

    def env(self, slot):
        e = dict(os.environ)
        for k in ("MAVEN_OPTS", "MAVEN_ARGS", "M2_HOME", "MAVEN_HOME", "_JAVA_OPTIONS", "JDK_JAVA_OPTIONS", "CLASSPATH"):
            e.pop(k, None)
        e["JAVA_HOME"] = str(self.jdk_maven)
        e["PATH"] = str(self.jdk_maven / "bin") + os.pathsep + e.get("PATH", "")
        if self.cfg.get("java_tool_options"):
            e["JAVA_TOOL_OPTIONS"] = self.cfg["java_tool_options"]
        tmp = self.work / "tmp" / str(slot)
        rmtree(tmp)
        tmp.mkdir(parents=True, exist_ok=True)
        e["TEMP"] = e["TMP"] = str(tmp)
        return e

    def preparar_worktree(self, slot, job):
        """Worktree persistente por (slot, projeto): trocar de bug e um `git checkout` incremental."""
        repo = REPO / job["projeto"]
        wt = self.work / "wt" / str(slot) / job["projeto"]
        log = []
        for tentativa in (1, 2):
            if (wt / ".git").exists():
                rc, o, e = git(wt, "checkout", "--force", "--detach", job["sha"])
                log.append(f"checkout rc={rc} {e.strip()[-300:]}")
                if rc == 0:
                    rc, o, e = git(wt, "clean", "-ffdxq")
                    log.append(f"clean rc={rc} {e.strip()[-300:]}")
                if rc == 0:
                    break
            with self.git_locks[job["projeto"]]:
                rmtree(wt)
                git(repo, "worktree", "prune")
                wt.parent.mkdir(parents=True, exist_ok=True)
                rc, o, e = git(repo, "worktree", "add", "-f", "--detach", str(wt), job["sha"])
                log.append(f"worktree add rc={rc} {e.strip()[-300:]}")
            if rc == 0:
                break
        else:
            return wt, " | ".join(log)
        # Os 4 arquivos de metadados do dataset nao fazem parte do projeto original (e reprovam no RAT).
        rmtree(wt / ".bugs-dot-jar")
        return wt, None


def num_issue(bug):
    # versoes vizinhas no historico tem numeros de issue proximos: o checkout incremental fica pequeno
    m = re.search(r"-(\d+)_", bug)
    return int(m.group(1)) if m else 0


def limite_de(cfg, job):
    ref = (job.get("ref") or {}).get("segundos")
    if not ref:
        return 1800
    return int(min(max(ref * cfg["timeout_fator"] + 600, cfg["timeout_min_s"]), cfg["timeout_max_s"]))


def rodar_maven(amb, slot, job, wt, logpath, isolado, parar_evt, jdk, plexus=(), testes_no_maven=False):
    cfg = amb.cfg
    cmd, args = amb.comando(wt, job, isolado, jdk, plexus, testes_no_maven)
    limite = limite_de(cfg, job)
    t0 = time.time()
    motivo = None
    with open(logpath, "wb") as logf:
        logf.write(("# mvn " + " ".join(args) + "\n").encode("utf-8"))
        logf.flush()
        proc = Processo(cmd, wt, amb.env(slot), logf)
        amb.vivos[slot] = proc
        tam, t_tam = -1, time.time()
        while proc.poll() is None:
            time.sleep(1.0)
            now = time.time()
            try:
                s = os.path.getsize(logpath)
            except OSError:
                s = tam
            if s != tam:
                tam, t_tam = s, now
            if now - t0 > limite:
                motivo = "timeout"
            elif now - t_tam > cfg["sem_saida_s"]:
                motivo = "travado"
            elif parar_evt.is_set():
                motivo = "interrompido"
            if motivo:
                break
        rc = proc.poll()
        amb.vivos.pop(slot, None)
        proc.matar()  # mata tambem processos orfaos deixados pelos testes
    secs = round(time.time() - t0)
    amb.medidas[slot] = (proc.pico_mb, proc.cpu_s)
    return rc, motivo, secs, limite, args


def executar(amb, slot, job, parar_evt):
    """Roda um bug do inicio ao fim e grava out/<projeto>/<bug>/{result.json, maven.log.gz, tests.tsv.gz}."""
    od = OUT / job["projeto"] / job["bug"]
    od.mkdir(parents=True, exist_ok=True)
    res = {"projeto": job["projeto"], "bug": job["bug"], "sha": job["sha"], "modulos": job["modulos"],
           "jdk": amb.jdk, "maven": amb.maven_versao, "inicio": agora(), "slot": slot}
    t0 = time.time()
    try:
        wt, erro = amb.preparar_worktree(slot, job)
        res["seg_checkout"] = round(time.time() - t0)
        if erro:
            res.update(status="checkout_falhou", primeiro_erro=erro[:800])
            return finalizar(od, res)
        logpath = od / "maven.log"
        isolado = False
        jdk = amb.jdk
        plexus = []
        testes_no_maven = False
        tentativa = transitorias = total_secs = 0
        pico_mb, cpu_s = 0, 0
        while True:
            tentativa += 1
            rc, motivo, secs, limite, args = rodar_maven(amb, slot, job, wt, logpath, isolado, parar_evt, jdk, plexus,
                                                         testes_no_maven)
            total_secs += secs
            mb, cs = amb.medidas.pop(slot, (None, None))
            pico_mb, cpu_s = max(pico_mb, mb or 0), cpu_s + (cs or 0)
            if motivo == "interrompido":
                return None
            texto = logpath.read_text(encoding="utf-8", errors="replace")
            an = analisar_log(texto)
            causa = an.get("causa")
            if motivo is None and causa == "fora_do_reator" and not isolado and len(job["modulos"]) == 1:
                isolado = True  # modulo fora do reator da raiz: roda so ele (-f modulo/pom.xml)
                continue
            if motivo is None and causa in ("lock", "rede") and transitorias < 2:
                transitorias += 1
                time.sleep(15)  # falha transitoria de rede/trava: tenta de novo
                git(wt, "clean", "-ffdxq")
                continue
            if motivo is None and an.get("falta_plexus") and an.get("goal_falhou") and len(plexus) < 6:
                chave = ":".join(an["goal_falhou"].split(":")[:2])
                if chave not in plexus:
                    plexus.append(chave)  # plugin antigo que contava com o plexus-utils injetado pelo Maven
                    git(wt, "clean", "-ffdxq")
                    continue
            if motivo is None and jdk in ("7", "6") and not testes_no_maven                     and "Currency data format is incorrect" in texto:
                # Surefire antigo (2.4) copia o java.home da JVM do Maven (8) para o fork no JDK 7, que entao le o
                # currency.data errado e nao roda nenhum teste: refaz com os testes na propria JVM do Maven.
                testes_no_maven = True
                git(wt, "clean", "-ffdxq")
                continue
            if motivo is None and causa in ("compilacao", "jdk_incompativel") and jdk in amb.degrau:
                res[f"erro_jdk{jdk}"] = an.get("primeiro_erro")
                with open(logpath, "rb") as fi, gzip.open(od / f"maven.jdk{jdk}.log.gz", "wb") as fo:
                    shutil.copyfileobj(fi, fo)
                jdk = amb.degrau[jdk]
                git(wt, "clean", "-ffdxq")
                continue
            break
        if plexus:
            res["plexus_utils_reposto"] = plexus
        if testes_no_maven:
            res["testes_jvm"] = "maven(8)"
        if pico_mb:
            res["ram_pico_mb"] = pico_mb   # memoria de pico do job (Maven + JVMs de teste)
        if cpu_s:
            res["cpu_s"] = cpu_s           # tempo de CPU somado; cpu_s/segundos = nucleos medios usados
        res.update(rc=rc, segundos=total_secs, limite=limite, tentativas=tentativa, jdk=jdk,
                   modo="raiz" if job["modulos"] == ["."] else ("modulo_isolado" if isolado else "reator"),
                   cmd="mvn " + " ".join(args))
        sure = coletar_surefire(wt)
        alvo_mods = set(job["modulos"])
        if job["modulos"] == ["."]:
            alvo = [c for cs in sure.values() for c in cs]
            outros = []
        else:
            alvo = [c for m, cs in sure.items() if m in alvo_mods for c in cs]
            outros = [c for m, cs in sure.items() if m not in alvo_mods for c in cs]
        res["testes"] = contar(alvo)
        if outros:
            res["testes_dependencias"] = contar(outros)
        if not alvo and an.get("testes_log") and job["modulos"] == ["."]:
            res["testes"] = an["testes_log"]
        falh = sorted({f"{c}#{m}" for c, m, st, _ in alvo if st in "FE"})
        res["n_falhando"] = len(falh)
        res["falhando"] = falh[:300]
        for k in ("causa", "goal_falhou", "primeiro_erro", "reator"):
            if an.get(k):
                res[k] = an[k]
        if motivo:
            res["status"] = motivo
            res.pop("causa", None)
        elif an.get("build") == "SUCCESS":
            res["status"] = "ok" if res["testes"]["total"] > 0 else "sem_testes"
        else:
            res["status"] = "falha_build"
        # comparacao com a referencia do dataset (.bugs-dot-jar/test-results.txt)
        ref = job.get("ref") or {}
        res["ref"] = {k: ref.get(k) for k in ("testes", "falhas", "erros", "pulados", "segundos")}
        res["ref"]["falhando"] = ref.get("falhando", [])[:300]
        res["ref"]["classes_falhando"] = ref.get("classes_falhando", [])[:300]
        if res["status"] in ("ok", "timeout", "travado") and (ref.get("falhando") or ref.get("classes_falhando")):
            if ref.get("falhando"):
                nossos = {norm_teste(t) for t in falh}
                refs = {norm_teste(t) for t in ref["falhando"]}
                res["ref_nivel"] = "metodo"
            else:
                nossos = {t.split("#")[0] for t in falh}
                refs = set(ref["classes_falhando"])
                res["ref_nivel"] = "classe"
            res["ref_reproduzida"] = refs <= nossos if res["status"] == "ok" else None
            res["ref_ausentes"] = sorted(refs - nossos)[:50]
            res["falhas_extras"] = len(nossos - refs)
        with gzip.open(od / "tests.tsv.gz", "wt", encoding="utf-8", newline="\n") as f:
            for m, cs in sorted(sure.items()):
                for c, n, st, t in cs:
                    f.write(f"{m}\t{c}\t{n}\t{st}\t{t}\n")
        with open(logpath, "rb") as fi, gzip.open(od / "maven.log.gz", "wb", compresslevel=6) as fo:
            shutil.copyfileobj(fi, fo)
        logpath.unlink()
    except Exception as ex:  # nunca derruba o lote por causa de um bug
        res.update(status="erro_interno", primeiro_erro=f"{type(ex).__name__}: {ex}"[:800])
    return finalizar(od, res)


def finalizar(od, res):
    res["fim"] = agora()
    escrever_json(od / "result.json", res)
    return res


# -------------------------------------------------------------------------------------------- orquestrador

def pid_vivo(pid):
    h = k32.OpenProcess(0x1000, False, pid)
    if not h:
        return False
    code = ctypes.c_uint32()
    k32.GetExitCodeProcess(h, ctypes.byref(code))
    k32.CloseHandle(h)
    return code.value == 259  # STILL_ACTIVE


def selecionar(cfg, args):
    inv = ler_inventario()
    jobs, pulados = [], collections.Counter()
    rx = re.compile(args.bugs) if args.bugs else None
    for j in inv:
        if args.projetos and j["projeto"] not in args.projetos:
            continue
        if rx and not rx.search(j["bug"]):
            continue
        rj = OUT / j["projeto"] / j["bug"] / "result.json"
        if rj.exists():
            if not (args.refazer or args.refazer_status or args.refazer_causa):
                pulados["ja_feito"] += 1
                continue
            try:
                r = json.loads(rj.read_text(encoding="utf-8"))
            except ValueError:
                r = {}
            ok = args.refazer or (args.refazer_status and r.get("status") in args.refazer_status) \
                or (args.refazer_causa and r.get("causa") in args.refazer_causa)
            if not ok:
                pulados["ja_feito"] += 1
                continue
        elif j.get("anterior") and not args.incluir_anteriores:
            pulados["testado_antes"] += 1
            continue
        jobs.append(j)
    return jobs, pulados


def arquivar_anterior(job):
    """Antes de refazer um bug, guarda o resultado antigo em tentativas/."""
    od = OUT / job["projeto"] / job["bug"]
    rj = od / "result.json"
    if not rj.exists():
        return
    try:
        r = json.loads(rj.read_text(encoding="utf-8"))
        tag = f"jdk{r.get('jdk', '?')}-{(r.get('fim') or '').replace(':', '')}"
    except ValueError:
        tag = "x"
    (od / "tentativas").mkdir(exist_ok=True)
    for n in ("result.json", "maven.log.gz", "tests.tsv.gz"):
        if (od / n).exists():
            os.replace(od / n, od / "tentativas" / f"{tag}.{n}")


def cmd_rodar(cfg, args):
    OUT.mkdir(parents=True, exist_ok=True)
    if LOCK.exists():
        try:
            pid = int(LOCK.read_text().strip())
        except ValueError:
            pid = 0
        if pid and pid != os.getpid() and pid_vivo(pid):
            sys.exit(f"Ja existe um lote rodando (pid {pid}). Use `status` ou `parar`.")
    LOCK.write_text(str(os.getpid()))
    PARAR.unlink(missing_ok=True)
    if args.sem_escada:
        cfg["escada_jdk"] = False
    amb = Ambiente(cfg, args.jdk or cfg["jdk_padrao"])
    amb.repo_local.mkdir(parents=True, exist_ok=True)
    jobs, pulados = selecionar(cfg, args)
    if args.limite:
        # amostra espalhada pelos projetos
        por = collections.defaultdict(list)
        for j in jobs:
            por[j["projeto"]].append(j)
        jobs = []
        while len(jobs) < args.limite and any(por.values()):
            for p in list(por):
                if por[p] and len(jobs) < args.limite:
                    jobs.append(por[p].pop(len(por[p]) // 2))
    mn = args.workers or cfg["min_workers"]
    mx = args.workers or cfg["max_workers"]
    mx = max(mx, mn)
    filas = collections.defaultdict(collections.deque)
    for j in sorted(jobs, key=lambda j: (j["projeto"], num_issue(j["bug"]), j["bug"])):
        filas[j["projeto"]].append(j)
    restante = {p: sum((j["ref"].get("segundos") or 120) for j in q) for p, q in filas.items()}
    total = len(jobs)
    print(f"[{agora()}] {total} bugs na fila ({dict(pulados)} pulados); workers {mn}-{mx}; JDK {amb.jdk}; "
          f"Maven {amb.maven_versao}{'; escada ' + '->'.join([amb.jdk] + [d for d in ("7", "6") if d in amb.degrau.values() and d != amb.jdk]) if amb.escada else ''}; trabalho em {amb.work}", flush=True)
    if k32:
        k32.SetThreadExecutionState(0x80000000 | 0x00000001)  # nao deixa o Windows suspender durante o lote

    lock = threading.Lock()
    rodando = {}      # slot -> (job, t0, thread)
    prontos = []      # resultados concluidos aguardando registro
    parar_evt = threading.Event()
    feitos = collections.Counter()
    n_feitos = 0
    cpu_ema = None
    t_adm = 0.0
    t_estado = 0.0
    t_ini = time.time()
    soma_real = soma_ref = 0.0
    medidor = Cpu()

    def trabalho(slot, job):
        r = executar(amb, slot, job, parar_evt)
        with lock:
            prontos.append((slot, job, r))

    def proximo():
        cand = [p for p, q in filas.items() if q]
        if not cand:
            return None
        ativos = collections.Counter(j["projeto"] for j, _, _ in rodando.values())
        p = max(cand, key=lambda p: restante[p] / (1 + ativos[p]))
        j = filas[p].popleft()
        restante[p] -= (j["ref"].get("segundos") or 120)
        return j

    def escolher_slot(job):
        livres = [s for s in range(1, 200) if s not in rodando]
        com_wt = [s for s in livres if (amb.work / "wt" / str(s) / job["projeto"] / ".git").exists()]
        return (com_wt or livres)[0]

    try:
        while True:
            # 1) registra os que terminaram
            with lock:
                fim, prontos[:] = prontos[:], []
            for slot, job, r in fim:
                rodando.pop(slot, None)
                if r is None:
                    continue
                n_feitos += 1
                feitos[r["status"]] += 1
                if r.get("segundos") and job["ref"].get("segundos"):
                    soma_real += r["segundos"]
                    soma_ref += job["ref"]["segundos"]
                t = r.get("testes") or {}
                rep = {True: " ref=ok", False: " ref=DIF", None: ""}[r.get("ref_reproduzida")]
                linha = (f"[{agora()[11:]}] {n_feitos}/{total} {r['status']:<15} {r['projeto']:<14} "
                         f"{r['bug'].replace('bugs-dot-jar_', ''):<28} {r.get('segundos', 0):>5}s "
                         f"jdk{r.get('jdk')} T={t.get('total', 0)} F={t.get('falhas', 0)}+{t.get('erros', 0)}{rep}"
                         f"{' [' + r['causa'] + ']' if r.get('causa') else ''} | ativos={len(rodando)}")
                print(linha, flush=True)
                with open(LOTE_LOG, "a", encoding="utf-8") as f:
                    f.write(linha + "\n")
            # 2) parada pedida?
            if PARAR.exists():
                modo = PARAR.read_text(encoding="utf-8", errors="replace").strip()
                for q in filas.values():
                    q.clear()
                if modo == "agora":
                    parar_evt.set()
            # 3) admite novos bugs conforme CPU/RAM
            now = time.time()
            cpu = medidor.pct()
            cpu_ema = cpu if cpu_ema is None else 0.7 * cpu_ema + 0.3 * cpu
            ram = ram_livre_gb()
            disco = shutil.disk_usage(amb.work).free / 2**30
            pend = sum(len(q) for q in filas.values())
            while pend and len(rodando) < mx and disco > cfg["disco_livre_min_gb"]:
                n = len(rodando)
                if n >= mn:
                    if now - t_adm < cfg["intervalo_admissao_s"] or cpu_ema > cfg["cpu_alvo"] \
                            or ram < cfg["ram_livre_min_gb"]:
                        break
                elif n > 0 and ram < 1.0 and now - t_adm < 60:
                    break
                job = proximo()
                slot = escolher_slot(job)
                if (OUT / job["projeto"] / job["bug"] / "result.json").exists():
                    arquivar_anterior(job)
                th = threading.Thread(target=trabalho, args=(slot, job), daemon=True)
                rodando[slot] = (job, now, th)
                th.start()
                t_adm = now
                pend -= 1
                if n + 1 >= mn:
                    break  # acima do minimo, um por vez
            # 4) estado para o comando `status`
            if now - t_estado > 5:
                t_estado = now
                try:  # config.json pode ser ajustado com o lote rodando (limites de CPU/RAM e tempos)
                    novo = carregar_cfg()
                    for k in ("cpu_alvo", "ram_livre_min_gb", "disco_livre_min_gb", "intervalo_admissao_s",
                              "timeout_fator", "timeout_min_s", "timeout_max_s", "sem_saida_s"):
                        cfg[k] = novo[k]
                    if not args.workers:  # min/max de workers tambem podem mudar com o lote rodando
                        mn, mx = novo["min_workers"], max(novo["max_workers"], novo["min_workers"])
                except Exception:
                    pass
                fator = (soma_real / soma_ref) if soma_ref else None
                rest_ref = sum(restante.values()) + sum((j["ref"].get("segundos") or 120) for j, _, _ in rodando.values())
                eta = rest_ref * (fator or 1.5) / max(len(rodando), 1)
                escrever_json(ESTADO, {
                    "pid": os.getpid(), "inicio": dt.datetime.fromtimestamp(t_ini).strftime("%Y-%m-%dT%H:%M:%S"),
                    "atualizado": agora(), "total": total, "feitos": n_feitos, "por_status": dict(feitos),
                    "pendentes": pend, "cpu": round(cpu_ema), "ram_livre_gb": round(ram, 1),
                    "disco_livre_gb": round(disco), "eta_horas": round(eta / 3600, 1),
                    "fator_tempo_vs_ref": round(fator, 2) if fator else None,
                    "workers_min": mn, "workers_max": mx,
                    "rodando": [{"slot": s, "projeto": j["projeto"], "bug": j["bug"], "ha_s": round(now - t0),
                                 "t0": round(t0), "limite_s": limite_de(cfg, j),
                                 "pico_mb": (lambda p: p.medidas()[0] if p else None)(amb.vivos.get(s))}
                                for s, (j, t0, _) in sorted(rodando.items())],
                })
            if not rodando and not pend:
                with lock:
                    if not prontos:
                        break
            time.sleep(2)
    except KeyboardInterrupt:
        print("\nInterrompido: encerrando os Mavens em curso (os bugs em andamento serao refeitos na retomada).")
        parar_evt.set()
        for _, _, th in list(rodando.values()):
            th.join(timeout=60)
    finally:
        LOCK.unlink(missing_ok=True)
        PARAR.unlink(missing_ok=True)
        if k32:
            k32.SetThreadExecutionState(0x80000000)
    h = (time.time() - t_ini) / 3600
    print(f"[{agora()}] fim: {n_feitos}/{total} em {h:.2f} h -> {dict(feitos)}", flush=True)
    if ESTADO.exists():
        try:
            e = json.loads(ESTADO.read_text(encoding="utf-8"))
            e.update(rodando=[], terminou=agora(), feitos=n_feitos, por_status=dict(feitos), pid=None)
            escrever_json(ESTADO, e)
        except ValueError:
            pass
    cmd_relatorio(cfg, args, silencioso=True)


# ------------------------------------------------------------------------------------------ status/relatorio

def ler_resultados():
    res = {}
    for p in PROJETOS:
        d = OUT / p
        if not d.is_dir():
            continue
        for b in os.listdir(d):
            rj = d / b / "result.json"
            if rj.exists():
                try:
                    res[(p, b)] = json.loads(rj.read_text(encoding="utf-8"))
                except ValueError:
                    pass
    return res


def tabela_projetos(inv, res):
    linhas = []
    for p in PROJETOS + ["TOTAL"]:
        bs = [j for j in inv if p == "TOTAL" or j["projeto"] == p]
        if not bs:
            continue
        rs = [res[(j["projeto"], j["bug"])] for j in bs if (j["projeto"], j["bug"]) in res]
        c = collections.Counter(r["status"] for r in rs)
        ant = sum(1 for j in bs if j.get("anterior") and (j["projeto"], j["bug"]) not in res)
        rep = sum(1 for r in rs if r.get("ref_reproduzida") is True)
        dif = sum(1 for r in rs if r.get("ref_reproduzida") is False)
        outros = len(rs) - c["ok"] - c["falha_build"] - c["timeout"] - c["travado"]
        linhas.append((p, len(bs), ant, len(rs), c["ok"], rep, dif, c["falha_build"], c["timeout"] + c["travado"],
                       outros, len(bs) - ant - len(rs), sum(r.get("segundos") or 0 for r in rs)))
    return linhas


CAB = ("projeto", "bugs", "antes", "rodados", "ok", "ref=ok", "ref=dif", "falha_build", "timeout", "outros", "pendentes")


def cmd_status(cfg, args):
    inv = ler_inventario()
    res = ler_resultados()
    print(("{:<16}" + "{:>12}" * 10).format(*CAB))
    for l in tabela_projetos(inv, res):
        print(("{:<16}" + "{:>12}" * 10).format(*l[:11]))
    try:  # o arquivo pode ter ficado vazio se a maquina desligou no meio da escrita
        e = json.loads(ESTADO.read_text(encoding="utf-8")) if ESTADO.exists() else None
    except ValueError:
        e = None
    if e:
        vivo = e.get("pid") and pid_vivo(e["pid"])
        print(f"\nlote: {'RODANDO' if vivo else 'parado'} | iniciado {e.get('inicio')} | atualizado {e.get('atualizado')}"
              f" | {e.get('feitos')}/{e.get('total')} | CPU {e.get('cpu')}% | RAM livre {e.get('ram_livre_gb')} GB"
              f" | disco {e.get('disco_livre_gb')} GB | ETA ~{e.get('eta_horas')} h")
        if vivo:
            for r in e.get("rodando", []):
                print(f"  slot {r['slot']:>2}  {r['projeto']:<14} {r['bug']:<44} {r['ha_s']:>5}s / {r['limite_s']}s")
    causas = collections.Counter((r.get("causa") or r["status"]) for r in res.values() if r["status"] != "ok")
    if causas:
        print("\nnao-ok por causa: " + ", ".join(f"{k}={v}" for k, v in causas.most_common()))


def cmd_relatorio(cfg, args, silencioso=False):
    inv = ler_inventario()
    res = ler_resultados()
    linhas = []
    for j in inv:
        r = res.get((j["projeto"], j["bug"]))
        ref = j.get("ref") or {}
        base = {"projeto": j["projeto"], "bug": j["bug"], "modulos": ",".join(j["modulos"]),
                "ref_testes": ref.get("testes"), "ref_falhas": (ref.get("falhas") or 0) + (ref.get("erros") or 0)
                if ref.get("testes") is not None else None, "ref_segundos": ref.get("segundos")}
        if r:
            t = r.get("testes") or {}
            base.update(origem="mvnlote", status=r["status"], causa=r.get("causa"), goal_falhou=r.get("goal_falhou"),
                        jdk=r.get("jdk"), modo=r.get("modo"), segundos=r.get("segundos"),
                        testes=t.get("total"), falhas=t.get("falhas"), erros=t.get("erros"), pulados=t.get("pulados"),
                        n_falhando=r.get("n_falhando"), ref_reproduzida=r.get("ref_reproduzida"),
                        falhas_extras=r.get("falhas_extras"), primeiro_erro=r.get("primeiro_erro"))
        elif j.get("anterior"):
            base.update(origem="anterior:" + j["anterior"], status="testado_antes")
        else:
            base.update(origem="", status="pendente")
        linhas.append(base)
    cols = ["projeto", "bug", "origem", "status", "causa", "goal_falhou", "jdk", "modo", "modulos", "segundos",
            "testes", "falhas", "erros", "pulados", "n_falhando", "ref_testes", "ref_falhas", "ref_reproduzida",
            "falhas_extras", "ref_segundos", "primeiro_erro"]
    with open(HERE / "resultados.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(cols)
        for l in linhas:
            w.writerow(["" if l.get(c) is None else l.get(c) for c in cols])
    with open(HERE / "resultados.jsonl", "w", encoding="utf-8", newline="\n") as f:
        for j in inv:
            r = res.get((j["projeto"], j["bug"]))
            f.write(json.dumps(r or {"projeto": j["projeto"], "bug": j["bug"],
                                     "status": "testado_antes" if j.get("anterior") else "pendente",
                                     "anterior": j.get("anterior")}, ensure_ascii=False) + "\n")
    md = [f"# Maven puro em lotes - resumo ({agora()})\n",
          "Uma linha por bug em `resultados.csv`; saida completa em `out/<projeto>/<bug>/`.\n",
          "| " + " | ".join(CAB) + " | horas de Maven |", "|---|" + "--:|" * 11]
    for l in tabela_projetos(inv, res):
        md.append("| " + " | ".join(str(x) for x in l[:11]) + f" | {l[11] / 3600:.1f} |")
    md.append("\n- **antes**: ja testados em rodadas antigas (nao repetidos). **ok**: build passou e os testes do "
              "modulo do patch rodaram.\n- **ref=ok**: todos os testes que falham na referencia do dataset "
              "(`.bugs-dot-jar/test-results.txt`) tambem falharam aqui. **ref=dif**: algum nao falhou.\n")
    nok = [r for r in res.values() if r["status"] != "ok"]
    if nok:
        md.append("## Nao-ok por causa\n\n| projeto | causa | n | exemplo |\n|---|---|--:|---|")
        c = collections.Counter((r["projeto"], r.get("causa") or r["status"]) for r in nok)
        for (p, k), n in sorted(c.items(), key=lambda x: (x[0][0], -x[1])):
            ex = next(r for r in nok if r["projeto"] == p and (r.get("causa") or r["status"]) == k)
            md.append(f"| {p} | {k} | {n} | `{ex['bug']}`: {(ex.get('primeiro_erro') or '')[:140].replace('|', '/')} |")
        g = collections.Counter(r["goal_falhou"] for r in nok if r.get("goal_falhou"))
        if g:
            md.append("\n## Goals que mais derrubam\n\n| goal | n |\n|---|--:|")
            md += [f"| {k} | {v} |" for k, v in g.most_common(15)]
    (HERE / "RESUMO.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    if not silencioso:
        print("\n".join(md[:16]))
    print(f"-> {HERE / 'RESUMO.md'}, resultados.csv, resultados.jsonl")


def cmd_parar(cfg, args):
    OUT.mkdir(parents=True, exist_ok=True)
    PARAR.write_text("agora" if args.agora else "suave", encoding="utf-8")
    print("Parada pedida: " + ("mata os Mavens em curso." if args.agora else "termina os bugs em curso e sai."))


def cmd_limpar(cfg, args):
    if LOCK.exists():
        sys.exit("Ha um lote rodando; pare-o antes.")
    work = Path(cfg["work"])
    rmtree(work / "wt")
    rmtree(work / "tmp")
    for p in PROJETOS:
        git(REPO / p, "worktree", "prune")
    print(f"worktrees removidos de {work} (o repositorio Maven local em {work / 'repo'} foi mantido)")


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("inventario")
    r = sub.add_parser("rodar")
    r.add_argument("--projetos", nargs="+", choices=PROJETOS)
    r.add_argument("--bugs", help="regex sobre o nome do bug")
    r.add_argument("--limite", type=int, help="roda so N bugs, espalhados pelos projetos (piloto)")
    r.add_argument("--workers", type=int, help="numero fixo de workers (padrao: adaptativo entre min e max)")
    r.add_argument("--jdk", choices=["6", "7", "8", "11"],
                   help="JDK inicial (padrao 8, com escada 8->7->6 na falha de compilacao)")
    r.add_argument("--sem-escada", action="store_true", help="nao refaz em JDK mais antigo quando a compilacao falha")
    r.add_argument("--refazer", action="store_true", help="refaz mesmo os que ja tem resultado")
    r.add_argument("--refazer-status", nargs="+", help="refaz os que terminaram com estes status")
    r.add_argument("--refazer-causa", nargs="+", help="refaz os que falharam com estas causas")
    r.add_argument("--incluir-anteriores", action="store_true", help="inclui os testados em rodadas antigas")
    sub.add_parser("status")
    sub.add_parser("relatorio")
    p = sub.add_parser("parar")
    p.add_argument("--agora", action="store_true")
    sub.add_parser("limpar")
    args = ap.parse_args()
    cfg = carregar_cfg()
    {"inventario": cmd_inventario, "rodar": cmd_rodar, "status": cmd_status, "relatorio": cmd_relatorio,
     "parar": cmd_parar, "limpar": cmd_limpar}[args.cmd](cfg, args)


if __name__ == "__main__":
    main()
