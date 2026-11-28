"""Orquestrador do mini-Astra.

A coordenação fica em CÓDIGO (este arquivo); o LLM só faz o trabalho cognitivo de cada papel.
Padrões aplicados (ver docs/estado-da-arte.md):
  1. verificador determinístico como fonte da verdade (verificar.py, sem LLM);
  2. papéis separados, cada um com prompt e ferramentas próprios (papeis/*.md);
  3. estado fora do modelo: tudo vira arquivo em registro/execucoes/<id>/;
  4. laços, limites e decisões de parada aqui, não no prompt.

Etapas:  literatura -> propositor <-> crítico -> formalizador <-> verificador -> juiz -> relatório

Cada agente é uma chamada headless do Claude Code (`claude -p --output-format json`).
No modo --calibracao, WebSearch/WebFetch são BLOQUEADOS por flag (não por pedido no prompt),
para o agente não buscar a solução publicada.

Uso (na raiz do repositório):
    python produto/harness/orquestrador.py produto/problemas/728 --teorema erdos_728 --calibracao
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
HARNESS = RAIZ / "produto" / "harness"
LEAN_PROJ = RAIZ / "produto" / "MiniAstra"
sys.path.insert(0, str(HARNESS))
import verificar  # noqa: E402

# Só as buscas no mathlib via MCP. As ferramentas de LSP (diagnósticos, metas) ficaram de fora:
# no Windows o servidor do Lean levava >5 min para carregar o mathlib a cada chamada (teste de 28/11).
# A checagem passa a ser o verificador determinístico, chamado pelo próprio agente.
FERRAMENTAS_LEAN = ["mcp__lean-lsp__lean_leansearch", "mcp__lean-lsp__lean_loogle",
                    "mcp__lean-lsp__lean_leanfinder", "mcp__lean-lsp__lean_local_search",
                    "Bash(python produto/harness/verificar.py:*)"]
PYTHON = ["Bash(python:*)", "Bash(python3:*)", "Bash(py:*)"]
SEMPRE_BLOQUEADAS = ["mcp__lean-lsp__lean_build"]
WEB = ["WebSearch", "WebFetch"]


class Execucao:
    """Guarda o estado da execução em disco e chama os agentes."""

    def __init__(self, problema: Path, args: argparse.Namespace):
        self.problema = problema
        self.args = args
        self.enunciado = (problema / "enunciado.md").read_text(encoding="utf-8")
        carimbo = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
        self.dir = RAIZ / "registro" / "execucoes" / f"{carimbo}-{problema.name}"
        self.dir.mkdir(parents=True, exist_ok=True)
        self.chamadas: list[dict] = []
        self.gasto = 0.0
        self.t0 = time.monotonic()
        self.log(f"# Execução {self.dir.name}\n\nmodo: {'calibração (sem web)' if args.calibracao else 'normal'}"
                 f" · modelo: {args.modelo or 'padrão'} · orçamento: US$ {args.orcamento}\n")

    # ---------- registro ----------
    def log(self, texto: str) -> None:
        with open(self.dir / "log.md", "a", encoding="utf-8") as f:
            f.write(texto + "\n")
        print(texto, flush=True)

    def salvar_estado(self, **extra) -> None:
        estado = {
            "problema": str(self.problema.relative_to(RAIZ)),
            "calibracao": self.args.calibracao,
            "gasto_usd_equivalente": round(self.gasto, 4),
            "minutos": round((time.monotonic() - self.t0) / 60, 1),
            "chamadas": self.chamadas,
            **extra,
        }
        (self.dir / "estado.json").write_text(json.dumps(estado, ensure_ascii=False, indent=2), encoding="utf-8")

    # ---------- agente ----------
    def agente(self, papel: str, tarefa: str, ferramentas: list[str], max_turnos: int) -> str:
        if self.gasto >= self.args.orcamento:
            raise RuntimeError(f"orçamento de US$ {self.args.orcamento} atingido")
        # o prompt do papel vai por ARQUIVO: no Windows o `claude` é um .cmd e um argumento
        # com quebra de linha corta a linha de comando (as flags seguintes eram perdidas)
        sistema = HARNESS / "papeis" / f"{papel}.md"
        bloqueadas = (WEB if self.args.calibracao else []) + SEMPRE_BLOQUEADAS
        ferramentas = [f for f in ferramentas if f not in bloqueadas]
        cmd = [
            shutil.which("claude") or "claude", "-p",
            "--output-format", "json",
            "--append-system-prompt-file", str(sistema),
            "--max-turns", str(max_turnos),
            "--max-budget-usd", str(round(self.args.orcamento - self.gasto, 2)),
            "--mcp-config", str(RAIZ / ".mcp.json"), "--strict-mcp-config",
            "--permission-mode", "acceptEdits",
            "--allowedTools", *ferramentas,
        ]
        if bloqueadas:
            cmd += ["--disallowedTools", *bloqueadas]
        if self.args.modelo:
            cmd += ["--model", self.args.modelo]

        n = len(self.chamadas) + 1
        (self.dir / f"{n:02d}-{papel}-prompt.md").write_text(tarefa, encoding="utf-8")
        self.log(f"\n## [{n:02d}] {papel} (máx. {max_turnos} turnos)")
        t = time.monotonic()
        env = dict(os.environ)
        home = Path.home()
        env["PATH"] = os.pathsep.join([str(home / ".elan" / "bin"), str(home / ".local" / "bin"), env.get("PATH", "")])
        try:
            proc = subprocess.run(cmd, input=tarefa, capture_output=True, text=True, encoding="utf-8",
                                  errors="replace", cwd=RAIZ, env=env, timeout=self.args.timeout_min * 60)
            saida, rc = proc.stdout, proc.returncode
        except subprocess.TimeoutExpired as e:
            saida = e.stdout.decode("utf-8", "replace") if isinstance(e.stdout, bytes) else (e.stdout or "")
            saida, rc = json.dumps({"result": f"TIMEOUT após {self.args.timeout_min} min", "is_error": True,
                                    "subtype": "timeout_orquestrador"}), 124
        try:
            r = json.loads(saida)
        except json.JSONDecodeError:
            r = {"result": saida[-4000:], "is_error": True}
        texto = r.get("result") or ""
        custo = float(r.get("total_cost_usd") or 0)
        self.gasto += custo
        info = {
            "n": n, "papel": papel, "segundos": round(time.monotonic() - t),
            "turnos": r.get("num_turns"), "custo_usd": round(custo, 4),
            "erro": r.get("is_error", False) or rc != 0,
            "subtipo": r.get("subtype"), "sessao": r.get("session_id"),
            "permissoes_negadas": [d.get("tool_name") for d in r.get("permission_denials") or []],
        }
        self.chamadas.append(info)
        (self.dir / f"{n:02d}-{papel}-resposta.md").write_text(texto, encoding="utf-8")
        self.log(f"{info['segundos']} s · {info['turnos']} turnos · US$ {info['custo_usd']} · erro={info['erro']} ({info['subtipo']})"
                 + (f" · permissões negadas: {info['permissoes_negadas']}" if info["permissoes_negadas"] else ""))
        self.salvar_estado()
        return texto


def json_final(texto: str) -> dict:
    """Pega o último objeto JSON de uma linha na resposta do agente."""
    for linha in reversed(texto.strip().splitlines()):
        linha = linha.strip().strip("`")
        if linha.startswith("{") and linha.endswith("}"):
            try:
                return json.loads(linha)
            except json.JSONDecodeError:
                pass
    return {}


def rodar(problema: Path, args: argparse.Namespace) -> None:
    ex = Execucao(problema, args)
    enun = ex.enunciado
    informal = ex.dir / "informal.md"
    lean = LEAN_PROJ / "MiniAstra" / f"{args.modulo}.lean"
    rel = lambda p: p.relative_to(RAIZ).as_posix()

    # 1) literatura
    if args.calibracao:
        ex.log("\n## literatura: PULADA (calibração: não procurar a solução publicada)")
        lit = "pulada (calibração)"
    else:
        lit = ex.agente("literatura", f"Problema:\n\n{enun}", ["WebSearch", "WebFetch"], 20)
        (ex.dir / "literatura.md").write_text(lit, encoding="utf-8")

    # 2) propositor <-> crítico
    critica = ""
    aceito = False
    alegacao = "(fase informal não rodou)"
    for rodada in range(1, args.rodadas_informais + 1):
        extra = f"\n\nA versão anterior foi REJEITADA pelo crítico:\n{critica}\nCorrija ou mude de abordagem." if critica else ""
        resp = ex.agente("propositor",
                         f"Problema:\n\n{enun}\n\nEscreva o argumento em `{rel(informal)}` (sobrescreva).{extra}",
                         ["Read", "Write", "Edit", *PYTHON], 40)
        alegacao = re.search(r"ALEGAÇÃO:\s*(.+)", resp)
        alegacao = alegacao.group(1).strip() if alegacao else "(não declarou)"
        ex.log(f"alegação do propositor: {alegacao}")
        if not informal.exists():
            # fallback em código: a resposta vira o argumento (o agente às vezes não grava o arquivo)
            ex.log("propositor não gravou o arquivo; usando a resposta dele como argumento")
            informal.write_text(resp, encoding="utf-8")
        r = ex.agente("critico",
                      f"Problema original:\n\n{enun}\n\nArgumento a criticar: `{rel(informal)}`",
                      ["Read", *PYTHON], 25)
        veredito = json_final(r)
        ex.log(f"crítico (rodada {rodada}): {json.dumps(veredito, ensure_ascii=False) or '(sem JSON)'}")
        # Bug achado no #728 (28/11): o crítico dizia "sem defeito fatal" para um argumento que
        # admitia a própria lacuna, e isso contava como "aceito". Agora só aceita se o propositor
        # também alegar prova completa.
        sem_defeito = bool(veredito) and not veredito.get("defeito_fatal", True)
        if sem_defeito and alegacao.lower().startswith("prova completa"):
            aceito = True
            break
        if sem_defeito:
            ex.log("crítico não achou defeito, mas o propositor não alega prova completa: NÃO aceito")
        critica = r[-3000:]

    # 3) formalizador <-> verificador (determinístico)
    resultado = None
    retorno = ""
    for tentativa in range(1, args.tentativas_lean + 1):
        base = f" Siga o argumento em `{rel(informal)}`." if informal.exists() else ""
        resp = ex.agente("formalizador",
                         f"Problema original:\n\n{enun}\n\nArquivo Lean: `{rel(lean)}` (crie ou edite). "
                         f"Teorema principal: `{args.teorema}`.{base}{retorno}",
                         ["Read", "Write", "Edit", *FERRAMENTAS_LEAN], 80)
        if not lean.exists():
            ex.log("formalizador não criou o arquivo Lean")
            retorno = "\n\nVocê não criou o arquivo. Crie-o."
            continue
        ex.log(f"verificador (tentativa {tentativa}): rodando Lean...")
        resultado = verificar.verificar(lean, [args.teorema])
        (ex.dir / f"verificacao-{tentativa}.md").write_text(verificar.relatorio_md(resultado), encoding="utf-8")
        ex.log(verificar.relatorio_md(resultado))
        if resultado["verificado_sem_ressalvas"]:
            break
        retorno = ("\n\nO verificador determinístico REJEITOU a versão atual:\n"
                   + verificar.relatorio_md(resultado) + "\nCorrija. Não enfraqueça o enunciado para fazer passar.")
    if lean.exists():
        shutil.copy(lean, ex.dir / lean.name)

    # 4) juiz de fidelidade
    juiz = {}
    if lean.exists():
        r = ex.agente("juiz", f"Enunciado original:\n\n{enun}\n\nArquivo Lean: `{rel(lean)}`; teorema `{args.teorema}`.",
                      ["Read"], 15)
        juiz = json_final(r)
        ex.log(f"juiz: {json.dumps(juiz, ensure_ascii=False)}")

    # 5) relatório (determinístico)
    sim = lambda b: "sim" if b else "não"
    linhas = [
        f"# Relatório: {problema.name}", "",
        f"- Modo: {'calibração (web bloqueada)' if args.calibracao else 'normal'}",
        f"- Literatura: {'pulada' if args.calibracao else 'ver literatura.md'}",
        f"- Alegação final do propositor: {alegacao}",
        f"- Argumento informal aceito (crítico sem defeito + prova completa): {sim(aceito)}",
    ]
    if resultado:
        t = resultado["teoremas"][args.teorema]
        linhas += [
            f"- Lean compilou: {sim(resultado['compilou'])}",
            f"- `sorry`: {resultado['sorry']}",
            f"- Axiomas extras: {', '.join(t['extras'] or []) or 'nenhum' if t['encontrado'] else 'teorema não encontrado'}",
            f"- Verificado sem ressalvas (kernel): {sim(resultado['verificado_sem_ressalvas'])}",
        ]
    else:
        linhas.append("- Lean: nenhum arquivo verificado")
    linhas += [
        f"- Juiz de fidelidade (LLM, não é prova): {juiz or 'sem veredito'}",
        f"- Chamadas de agente: {len(ex.chamadas)} · gasto equivalente: US$ {ex.gasto:.2f} · "
        f"tempo: {(time.monotonic() - ex.t0) / 60:.0f} min",
        "", "**O que este relatório NÃO garante:** que o enunciado em Lean é o problema que Erdős quis dizer. "
        "Isso exige leitura humana do enunciado formal.",
    ]
    (ex.dir / "relatorio.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    ex.salvar_estado(aceito_critico=aceito, verificacao=resultado, juiz=juiz)
    ex.log("\n" + "\n".join(linhas))


def main() -> None:
    p = argparse.ArgumentParser(description="Orquestrador do mini-Astra")
    p.add_argument("problema", type=Path, help="pasta com enunciado.md")
    p.add_argument("--teorema", required=True, help="nome do teorema principal em Lean")
    p.add_argument("--modulo", help="nome do arquivo Lean (padrão: derivado da pasta)")
    p.add_argument("--calibracao", action="store_true", help="bloqueia web e pula literatura")
    p.add_argument("--modelo", default=None)
    p.add_argument("--orcamento", type=float, default=40.0, help="teto em US$ (equivalente) por execução")
    p.add_argument("--rodadas-informais", type=int, default=3)
    p.add_argument("--tentativas-lean", type=int, default=4)
    p.add_argument("--timeout-min", type=int, default=60, help="limite por chamada de agente")
    a = p.parse_args()
    problema = a.problema.resolve()
    a.modulo = a.modulo or ("P" + re.sub(r"\W", "_", problema.name).title().replace("_", ""))
    rodar(problema, a)


if __name__ == "__main__":
    main()
