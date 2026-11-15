"""Painel + executor da fila Maven puro (bugs-dot-jar). Somente biblioteca padrao.

Exemplos (cmd/PowerShell):
  painel-maven.cmd --estilo claude                 # executa a fila E mostra o painel (padrao: 6 workers)
  painel-maven.cmd --estilo github --workers 8
  painel-maven.cmd --so-painel --estilo claude     # apenas observa (fila rodando em outro terminal)
  painel-maven.cmd --excluir camel --timeout 900   # pula o camel, timeout padrao 900 s
  painel-maven.cmd --projetos accumulo,flink
  painel-maven.cmd --so-painel --uma-vez --sem-cor # imprime uma vez (teste)
Ctrl+C: para os workers, mata a arvore dos processos e libera as reservas dos bugs interrompidos.
Retomar = rodar de novo (bugs com summary.txt sao pulados).
"""
import argparse, hashlib, os, re, shutil, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = Path(r"E:\bugsjar-maven-puro")
LISTA = HERE / "lista_maven_puro.txt"
RUNNER = HERE / "run_one_maven.sh"
TIMEOUT_POR_PROJETO = {"commons-math": 1500}  # suite completa e longa

ORDEM = ["ok", "falha", "timeout", "checkout", "rodando", "pendente"]
TC = {"orange": (217, 119, 87), "green": (57, 211, 83), "red": (248, 81, 73), "yellow": (210, 153, 34),
      "grey": (110, 118, 129), "dim": (48, 54, 61), "blue": (88, 166, 255), "white": (230, 237, 243)}
GH = [(22, 27, 34), (14, 68, 41), (0, 109, 50), (38, 166, 65), (57, 211, 83)]  # escala de verdes do GitHub
COR = True


def c(txt, cor, bold=False):
    if not COR:
        return txt
    r, g, b = TC.get(cor, cor) if isinstance(cor, str) else cor
    return f"\x1b[{'1;' if bold else ''}38;2;{r};{g};{b}m{txt}\x1b[0m"


def fmt(sec):
    sec = int(sec)
    h, r = divmod(sec, 3600)
    m, s = divmod(r, 60)
    return f"{h}h{m:02d}m" if h else (f"{m}m{s:02d}s" if m else f"{s}s")


def bar(n, tot, w=24, cor="orange"):
    f = int(w * n / tot) if tot else 0
    return c("█" * f, cor) + c("░" * (w - f), "dim")


def stack(k, tot, w=20):
    """Barra empilhada por status: verde ok, vermelho falha, amarelo timeout/checkout, azul rodando, cinza pendente."""
    if not tot:
        return c("░" * w, "dim")
    cells, used = [], 0
    for key, cor in (("ok", "green"), ("falha", "red"), ("timeout", "yellow"), ("checkout", "yellow"), ("rodando", "blue")):
        n_ = k.get(key, 0)
        if n_:
            m = max(1, round(w * n_ / tot))
            cells.append((m, cor))
            used += m
    while used > w:
        i = max(range(len(cells)), key=lambda j: cells[j][0])
        cells[i] = (cells[i][0] - 1, cells[i][1])
        used -= 1
    return "".join(c("█" * m, cor) for m, cor in cells) + c("░" * (w - used), "dim")


def spark(st, now, buckets=12, minutos=5):
    """Grafico de ritmo: conclusoes por faixa de 5 min nas ultimas 60 min."""
    vals = [0] * buckets
    for v in st.values():
        if "fim" in v:
            idx = int((now - v["fim"]) // (minutos * 60))
            if 0 <= idx < buckets:
                vals[buckets - 1 - idx] += 1
    mx = max(vals)
    chars = "▁▂▃▄▅▆▇█"
    s = "".join(chars[min(7, int(7 * x / mx))] if mx else chars[0] for x in vals)
    return c(s, "orange"), sum(vals)


def clawd(now, mood="work"):
    """Clawd (mascote do Claude Code) em 3 linhas de 9 colunas, animado."""
    blink = int(now * 2) % 14 == 0
    top = " ▐█████▌ " if blink else " ▐▛███▜▌ "
    feet = ["  ▘▘ ▝▝  ", "  ▝▝ ▘▘  "][int(now * 3) % 2] if mood == "work" else "  ▘▘ ▝▝  "
    if mood == "done":
        top = "✦▐▛███▜▌✦"
    return [c(top, "orange"), c("▝▜█████▛▘", "orange"), c(feet, "orange")]


FRASES = ["mastigando bugs em paralelo", "o reactor do Maven é grande, paciência", "baixando o mundo do Maven Central",
          "torcendo por um BUILD SUCCESS", "compilando com fé", "camel de novo, né?"]


def frase(now, cnt):
    if cnt["pendente"] == 0 and cnt["rodando"] == 0:
        return "tudo varrido! hora do repasse dos que falharam"
    if cnt["rodando"] == 0:
        return "esperando a fila…"
    return FRASES[int(now / 10) % len(FRASES)]


def mood_de(cnt):
    if cnt["pendente"] == 0 and cnt["rodando"] == 0:
        return "done"
    return "work" if cnt["rodando"] else "idle"


def cabecalho(now, cnt, right):
    cl = clawd(now, mood_de(cnt))
    return [f" {cl[i]}  {right[i]}" for i in range(3)]


ANSI = re.compile(r"\x1b\[[0-9;]*m")


def clip(l, W):
    """Corta a linha na largura visivel do terminal (evita quebra e piscar)."""
    vis, out, i = 0, [], 0
    while i < len(l):
        m = ANSI.match(l, i)
        if m:
            out.append(m.group())
            i = m.end()
            continue
        if vis >= W - 1:
            break
        out.append(l[i])
        vis += 1
        i += 1
    return "".join(out) + ("\x1b[0m" if COR else "")


# ------------------------------------------------------------------ dados
def itens(projetos, excluir):
    out = []
    for l in LISTA.read_text(encoding="utf-8").splitlines():
        if l.strip():
            p, b = l.split()
            if (not projetos or p in projetos) and p not in excluir:
                out.append((p, b))
    return out


def ler(items):
    now = time.time()
    st = {}
    for p, b in items:
        d = BASE / p / b
        s = d / "summary.txt"
        if s.exists():
            try:
                kv = dict(x.split("=", 1) for x in s.read_text(encoding="utf-8").strip().split(";") if "=" in x)
            except Exception:
                kv = {}
            k = kv.get("status", "")
            cat = {"BUILD_SUCCESS": "ok", "BUILD_FAILURE": "falha", "timeout": "timeout", "checkout_falhou": "checkout"}.get(k, "falha")
            st[(p, b)] = dict(cat=cat, status=k, segundos=int(kv.get("segundos", 0) or 0), testes=kv.get("testes", ""),
                              fim=s.stat().st_mtime)
        elif (d / ".claim").exists():
            ini = (d / ".claim").stat().st_mtime
            st[(p, b)] = dict(cat="rodando", ini=ini, dur=now - ini, log=d / "maven.log")
        else:
            st[(p, b)] = dict(cat="pendente")
    return st


def progresso_log(log: Path):
    try:
        with open(log, "rb") as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - 6000))
            t = f.read().decode("utf-8", "replace")
    except Exception:
        return "iniciando…"
    mod = re.findall(r"Building (.+?)\s+\[(\d+)/(\d+)\]", t)
    run = re.findall(r"Running (\S+)", t)
    s = ""
    if mod:
        s = f"módulo {mod[-1][1]}/{mod[-1][2]} {mod[-1][0][:34]}"
    if run:
        s += ("  ▸ " if s else "") + run[-1].split(".")[-1][:32]
    return s or "baixando/compilando…"


def hash7(bug):
    m = re.search(r"_([0-9a-f]{7,})$", bug)
    return (m.group(1) if m else hashlib.md5(bug.encode()).hexdigest())[:7]


def curto(bug):
    m = re.match(r"bugs-dot-jar_(.+)_([0-9a-f]+)$", bug)
    return f"{m.group(1)}@{m.group(2)[:4]}" if m else bug


def contagem(st, filtro=None):
    cnt = {k: 0 for k in ORDEM}
    for (p, b), v in st.items():
        if filtro is None or p == filtro:
            cnt[v["cat"]] += 1
    return cnt


# ------------------------------------------------------------------ estilo "claude"
SPIN = "✻✽✶✳✢·✢✳✶✽"
VERBOS = ["Compilando", "Resolvendo dependências", "Cozinhando", "Rodando testes", "Fervendo o reactor", "Farejando bugs"]


def render_claude(st, t0, args, W):
    now = time.time()
    n = len(st)
    cnt = contagem(st)
    done = n - cnt["pendente"] - cnt["rodando"]
    sess = [v for v in st.values() if "fim" in v and v["fim"] >= t0]
    spin = SPIN[int(now * 6) % len(SPIN)]
    verbo = VERBOS[int(now / 8) % len(VERBOS)]
    L = []
    wk = "?" if args.so_painel else str(args.workers)
    info = f"({fmt(now - t0)} · ↓ {len(sess)} nesta sessão · {wk} workers · timeout {args.timeout}s)"
    L += cabecalho(now, cnt, [f"{c(spin, 'orange', True)} {c(verbo + '…', 'orange')} {c(info, 'grey')}",
                              c("⎿ Ctrl+C para parar (libera os bugs interrompidos)", "grey"),
                              c("“" + frase(now, cnt) + "”", "grey")])
    L.append("")
    eta = ""
    if sess and now - t0 > 120:
        taxa = len(sess) / (now - t0)
        eta = f"  ETA ~{fmt((cnt['pendente'] + cnt['rodando']) / taxa)} (ritmo da sessão: {taxa * 3600:.0f}/h)"
    L.append(f" {c('●', 'orange')} {c('Progresso', 'white', True)}  {stack(cnt, n, 28)} {done}/{n} {100 * done // max(n, 1)}%{c(eta, 'grey')}")
    sp, ult = spark(st, now)
    L.append(f"   ⎿ ritmo (60 min, faixas de 5) {sp} {c(str(ult) + ' bugs/h', 'grey')}")
    L.append(f"   ⎿ {c('✔ ' + str(cnt['ok']), 'green')}  {c('✘ ' + str(cnt['falha']), 'red')}  {c('⏱ ' + str(cnt['timeout']), 'yellow')}  "
             f"{c('⚠ ' + str(cnt['checkout']), 'yellow')}  {c('▶ ' + str(cnt['rodando']), 'blue')}  {c('○ ' + str(cnt['pendente']), 'grey')}")
    L.append("")
    L.append(f" {c('●', 'orange')} {c('Por projeto', 'white', True)}")
    for p in sorted({p for p, _ in st}, key=[p for p, _ in st].index):
        k = contagem(st, p)
        tot = sum(k.values())
        dn = tot - k["pendente"] - k["rodando"]
        L.append(f"   ⎿ {p:<15}{stack(k, tot, 20)} {dn:>3}/{tot:<3} "
                 f"{c('✔' + str(k['ok']), 'green')} {c('✘' + str(k['falha']), 'red')} {c('⏱' + str(k['timeout']), 'yellow')}"
                 f"{c(' ▶' + str(k['rodando']), 'blue') if k['rodando'] else ''}")
    L.append("")
    run = sorted([(k, v) for k, v in st.items() if v["cat"] == "rodando"], key=lambda x: -x[1]["dur"])
    L.append(f" {c('●', 'orange')} {c('Rodando agora', 'white', True)} {c('(' + str(len(run)) + ')', 'grey')}")
    for (p, b), v in run:
        s2 = SPIN[int(now * 6 + hash(b)) % len(SPIN)]
        L.append(f"   ⎿ {c(s2, 'orange')} {p}/{curto(b)}  {c(fmt(v['dur']), 'yellow')}  {c(progresso_log(v['log']), 'grey')}"[: W + 60])
    if not run:
        L.append(c("   ⎿ (nenhum)", "grey"))
    L.append("")
    L.append(f" {c('●', 'orange')} {c('Últimos resultados', 'white', True)}")
    rec = sorted([(k, v) for k, v in st.items() if "fim" in v], key=lambda x: -x[1]["fim"])[:8]
    for (p, b), v in rec:
        ic = {"ok": c("✔", "green"), "falha": c("✘", "red"), "timeout": c("⏱", "yellow"), "checkout": c("⚠", "yellow")}[v["cat"]]
        L.append(f"   ⎿ {ic} {p}/{curto(b)}  {c(fmt(v['segundos']), 'grey')}  {c(v['status'], 'grey')}  {c(v['testes'][:44], 'grey')}")
    return L


# ------------------------------------------------------------------ estilo "github"
def cel_cor(items_cell, st):
    cats = [st[i]["cat"] for i in items_cell]
    if "rodando" in cats:
        return TC["blue"]
    ok = cats.count("ok")
    if ok:
        return GH[min(4, 1 + (3 * ok) // len(cats))]  # 1..4 conforme a fracao de sucessos
    if "timeout" in cats:
        return TC["yellow"]
    if "falha" in cats or "checkout" in cats:
        return TC["red"]
    return TC["dim"]


def render_github(st, t0, args, W):
    now = time.time()
    n = len(st)
    cnt = contagem(st)
    done = n - cnt["pendente"] - cnt["rodando"]
    L = []
    sp, ult = spark(st, now)
    L += cabecalho(now, cnt, [
        f"{c('bugs-dot-jar', 'white', True)} {c('/', 'grey')} {c('maven-puro', 'white', True)}  "
        f"{c('● ' + str(cnt['rodando']) + ' running', 'blue')}  {c(f'{done} commits', 'green')} {c(f'· {fmt(now - t0)}', 'grey')}",
        c(f"{done} of {n} bugs · {cnt['ok']} passing · {cnt['falha'] + cnt['checkout']} failing · {cnt['timeout']} timed out", "grey"),
        f"{c('activity', 'grey')} {sp} {c(str(ult) + '/h', 'grey')}  {c('“' + frase(now, cnt) + '”', 'grey')}"])
    L.append("")
    L.append(f" {c('Contribution graph', 'white', True)}  {c('cada ■ = bug(s) do projeto; verde = BUILD_SUCCESS, vermelho = falha, amarelo = timeout, azul = rodando', 'grey')}")
    larg = max(10, min(70, (W - 26) // 2))
    for p in sorted({p for p, _ in st}, key=[p for p, _ in st].index):
        its = [k for k in st if k[0] == p]
        cells = min(len(its), larg)
        grp = [[] for _ in range(cells)]
        for i, k in enumerate(its):
            grp[i * cells // len(its)].append(k)
        row = "".join(c("■ ", cel_cor(g, st)) for g in grp)
        k = contagem(st, p)
        L.append(f"   {p:<15}{row}{c(str(len(its)), 'grey')}")
    L.append(c("   Less ", "grey") + "".join(c("■ ", g) for g in GH) + c("More  ", "grey") + c("■ ", "red") + c("fail ", "grey") + c("■ ", "yellow") + c("timeout ", "grey") + c("■ ", "blue") + c("running", "grey"))
    L.append("")
    run = sorted([(k, v) for k, v in st.items() if v["cat"] == "rodando"], key=lambda x: -x[1]["dur"])
    L.append(f" {c('In progress', 'white', True)} {c('(' + str(len(run)) + ')', 'grey')}")
    for (p, b), v in run:
        frame = "◐◓◑◒"[int(now * 4 + hash(b)) % 4]
        L.append(f"   {c(frame, 'blue')} {c(hash7(b), 'yellow')} {p}/{curto(b)}  {c(fmt(v['dur']), 'grey')}  {c(progresso_log(v['log']), 'grey')}"[: W + 60])
    if not run:
        L.append(c("   (nenhum)", "grey"))
    L.append("")
    L.append(f" {c('git log --graph', 'white', True)}")
    rec = sorted([(k, v) for k, v in st.items() if "fim" in v], key=lambda x: -x[1]["fim"])[:12]
    for i, ((p, b), v) in enumerate(rec):
        cor = {"ok": "green", "falha": "red", "timeout": "yellow", "checkout": "yellow"}[v["cat"]]
        head = c(" (HEAD -> maven-puro)", "blue") if i == 0 else ""
        L.append(f"   {c('*', cor)} {c(hash7(b), 'yellow')}{head} {c({'ok': 'pass', 'falha': 'fail', 'timeout': 'timeout', 'checkout': 'checkout'}[v['cat']], cor)}: "
                 f"{p} {curto(b)} {c('· ' + fmt(v['segundos']) + ' · ' + v['testes'][:40], 'grey')}")
    return L


# ------------------------------------------------------------------ execucao
procs, procs_lock, parar = {}, threading.Lock(), threading.Event()


def bash_exe():
    for p in (r"C:\Program Files\Git\bin\bash.exe", r"C:\Program Files (x86)\Git\bin\bash.exe"):
        if os.path.exists(p):
            return p
    g = shutil.which("git")
    if g:
        cand = Path(g).resolve().parents[1] / "bin" / "bash.exe"
        if cand.exists():
            return str(cand)
    sys.exit("Git Bash nao encontrado (bash do WSL nao serve: os caminhos /e/... sao do Git Bash).")


def worker(item, bash, timeout_padrao):
    if parar.is_set():
        return
    p, b = item
    env = dict(os.environ, MVN_TIMEOUT=str(TIMEOUT_POR_PROJETO.get(p, timeout_padrao)))
    pr = subprocess.Popen([bash, str(RUNNER).replace("\\", "/"), p, b], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    with procs_lock:
        procs[item] = pr
    pr.wait()
    with procs_lock:
        procs.pop(item, None)


def matar_tudo():
    with procs_lock:
        ps = list(procs.values())
    for pr in ps:
        subprocess.run(["taskkill", "/PID", str(pr.pid), "/T", "/F"], capture_output=True)


def liberar_reservas(items):
    n = 0
    for p, b in items:
        d = BASE / p / b
        if (d / ".claim").exists() and not (d / "summary.txt").exists():
            shutil.rmtree(d / ".claim", ignore_errors=True)
            n += 1
    return n


def main():
    global COR
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--estilo", choices=["claude", "github"], default="claude")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--timeout", type=int, default=900, help="segundos por bug (commons-math usa 1500)")
    ap.add_argument("--projetos", default="")
    ap.add_argument("--excluir", default="")
    ap.add_argument("--so-painel", action="store_true", help="nao executa, so observa")
    ap.add_argument("--uma-vez", action="store_true", help="imprime um quadro e sai")
    ap.add_argument("--sem-cor", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="mostra o que executaria e sai")
    a = ap.parse_args()
    COR = not a.sem_cor
    os.system("")  # habilita ANSI no console do Windows
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    items = itens({x for x in a.projetos.split(",") if x}, {x for x in a.excluir.split(",") if x})
    st = ler(items)
    todo = [k for k in items if st[k]["cat"] == "pendente"]
    if a.dry_run:
        print(f"{len(todo)} bugs a executar, {a.workers} workers, timeout {a.timeout}s (commons-math {TIMEOUT_POR_PROJETO['commons-math']}s)")
        for k in todo[:5]:
            print("  bash run_one_maven.sh", *k)
        return
    render = render_claude if a.estilo == "claude" else render_github
    t0 = time.time()
    ex = fut = None
    if not a.so_painel:
        liberar_reservas(items)  # reservas orfas de execucoes anteriores
        st = ler(items)
        todo = [k for k in items if st[k]["cat"] == "pendente"]
        bash = bash_exe()
        ex = ThreadPoolExecutor(max_workers=a.workers)
        fut = [ex.submit(worker, k, bash, a.timeout) for k in todo]
    try:
        if not a.uma_vez:
            sys.stdout.write("\x1b[?25l\x1b[2J")
        while True:
            st = ler(items)
            W = shutil.get_terminal_size((120, 40)).columns
            L = [clip(l, W) for l in render(st, t0, a, W)]
            if a.uma_vez:
                print("\n".join(L))
                break
            sys.stdout.write("\x1b[H" + "\n".join(l + "\x1b[K" for l in L) + "\n\x1b[J")
            sys.stdout.flush()
            if fut is not None and all(f.done() for f in fut):
                break
            time.sleep(1)
    except KeyboardInterrupt:
        pass
    finally:
        if not a.uma_vez:
            sys.stdout.write("\x1b[?25h\n")
        if ex is not None:
            parar.set()
            matar_tudo()
            ex.shutdown(wait=True, cancel_futures=True)
            time.sleep(1)
            n = liberar_reservas(items)
            st = ler(items)
            cnt = contagem(st)
            print(f"Parado. {cnt['ok']} ok, {cnt['falha']} falha, {cnt['timeout']} timeout, {cnt['pendente'] + n} pendentes ({n} interrompidos liberados).")


if __name__ == "__main__":
    main()
