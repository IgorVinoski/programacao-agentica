# Diário

Regra: **a previsão é escrita e commitada ANTES da etapa**, e o resultado é escrito depois. Cada pessoa usa a própria seção ou o próprio arquivo (`diario-igor.md` etc.).

## Modelo de entrada

### AAAA-MM-DD — [etapa] — [quem]
**Previsão (antes):** tempo esperado / o que vou delegar / onde acho que vai travar
**Ferramentas:** harness, modelo e versão
**O que aconteceu:**
**Aceitei / refiz / nem deleguei:**
**Travei em / precisei aprender:**
**Horas:** · **Gasto:**

---

## Tabela de problemas

| Problema | Status no site | Agente alegou? | Compilou? | `sorry` | Axiomas extras | Enunciado fiel? (meu julgamento) | Já existia? |
|---|---|---|---|---|---|---|---|
| teste-impares (controle) | trivial | prova completa | sim | 0 | nenhum | sim (juiz: fiel) | sim (exercício clássico) |
| #728 (calibração, sem web) | resolvido por IA (jan/2026) | prova **com lacunas** (2 rodadas) | sim | 1 (`erdos_728`) | `sorryAx` | **equivalente ao gabarito** da DeepMind (comparação feita pelo agente); o juiz-LLM disse "não fiel" (falso negativo) | sim (Barreto + GPT-5.2, Lean por Alexeev/Aristotle) |

---

### 2026-11-25 — Pesquisa complementar e montagem do ambiente — Igor (executado pelo agente)
**Previsão (antes):** não registrada antes da etapa. Pedi ao agente para "começar o que precisa ser feito" sem escrever a previsão primeiro. Fica anotado como falha de processo; a partir da calibração (#728), a previsão vem antes.
**Ferramentas:** Claude Code 2.1.270 (desktop, Windows 11), modelo Claude Opus 5.5; elan 4.4.0; uv 0.13.10; lean-lsp-mcp (via uvx); Lean/mathlib pelo template `math` do lake (versão exata registrada quando o build terminar).
**O que aconteceu:**
- Pedi ao agente para pesquisar como a IA está sendo usada para resolver problemas de matemática e para repensar o tema com foco na orquestração dos agentes no código. Ele ampliou o `docs/estado-da-arte.md` (FLT em Lean pela Anthropic, LeanMarathon, ICML AI4Math, Numina-Lean-Agent, e os quatro padrões de orquestração).
- Ele também propôs uma hipótese nova (foco em orquestração). **Rejeitei e mantive a hipótese original** da proposta de 15/11. A pesquisa ficou só como contexto.
- Instalação (aprovei os downloads): elan, uv, projeto `produto/MiniAstra` (Lean + mathlib, cache de cerca de 5 GB).
- O agente escreveu `produto/harness/verificar.py` (etapa 4, sem LLM: compilou? `sorry`? axiomas extras?) e três arquivos de controle em `produto/harness/testes/` (limpo, com `sorry`, com `axiom`).
- Configurou o `.mcp.json` com o `lean-lsp-mcp`, para o agente enxergar o Lean.
**Aceitei / refiz / nem deleguei:** aceitei a pesquisa (falta conferir as fontes primárias antes de citar) e a infraestrutura. Rejeitei a troca de hipótese. Ainda **não li** o `verificar.py` com atenção, então não sei explicá-lo linha a linha (pendência para o critério de domínio).
**Travei em / precisei aprender:** nada ainda; tudo foi delegado.
**Horas:** ~1 h (contando a espera do download) · **Gasto:** assinatura (sem custo extra de API)

#### Resultado do teste do verificador (2026-11-25, mesmo dia)
- Ambiente pronto: **Lean 4.37.0-rc1 + mathlib v4.37.0-rc1**. Criar o projeto e baixar o cache levou **42 min**.
- Arquivos de controle: `Limpo` passa; `ComSorry` e `ComAxioma` são rejeitados (`sorryAx` e o axioma `atalho` aparecem como extras). O veredito final saiu certo desde a 1ª versão.
- **Bug achado no teste:** a contagem de `sorry` dava 0, porque o Lean 4.37 escreve "declaration uses \`sorry\`" com crase e o regex esperava aspas simples. O `sorry` só era pego pelo `sorryAx`. Corrigido. Lição: o agente escreveu o parser a partir do formato de uma versão antiga do Lean; sem os arquivos de controle, eu não teria visto.
- **Tempo:** a 1ª execução levou **18 min** (cache frio no Windows); depois, cerca de 105 s por arquivo, porque o Lean rodava 2 vezes. Passei a rodar uma vez só: cerca de 45 s por arquivo (houve um pico isolado de 330 s). Isso pesa no harness: **cada tentativa do agente custa pelo menos ~45 s só para carregar o mathlib**. O lean-lsp-mcp mantém o servidor aberto e deve ser bem mais rápido para o laço do agente; o `verificar.py` fica como juiz final.

---

### 2026-11-28 — Orquestrador e teste do pipeline — Igor (executado pelo agente)
**Previsão (antes):** **não registrada.** O agente perguntou (4 perguntas: resultado em Lean, gargalo, fidelidade, teto de gasto); preferi pular as previsões e ir direto ao problema. Fica registrado como decisão minha.
**Teto de gasto:** não definido por mim; o orquestrador usa US$ 40 (equivalente na assinatura) por execução como padrão (`--orcamento`).
**Ferramentas:** Claude Code 2.1.270 headless (`claude -p`), modelo padrão (Claude Opus 5.5); Lean 4.37.0-rc1 + mathlib; lean-lsp-mcp.
**O que foi construído:** `produto/harness/orquestrador.py` + papéis em `produto/harness/papeis/` (literatura, propositor, crítico, formalizador, juiz). Coordenação em código; cada papel é um `claude -p` com ferramentas próprias; no modo `--calibracao` a web é bloqueada **por flag** (`--disallowedTools`), não por pedido no prompt. Tudo de cada execução vai para `registro/execucoes/<id>/` (prompts, respostas, custo, turnos, verificações).
**Enunciado do #728:** o erdosproblems.com bloqueia acesso automático (403). Usei a docstring do `formal-conjectures` (DeepMind). Ela traz um aviso importante: **o site mostra uma versão trivial do problema**, diferente da que Erdős quis dizer. A docstring também descreve a solução; o agente recebe **só o enunciado**. A formalização da DeepMind ficou fora do repositório, como gabarito para depois.

**Problemas achados no teste com um problema trivial (soma dos ímpares = n²):**
1. *1ª tentativa:* nenhum agente conseguia gravar arquivos ("preciso da sua aprovação"). Causa: no Windows o `claude` é um `.cmd`; o prompt do papel, passado como argumento com quebras de linha, **cortava a linha de comando** e as flags de permissão seguintes se perdiam. Correção: `--append-system-prompt-file`. Para achar isso precisei reproduzir a chamada isolada, flag a flag.
2. *2ª tentativa:* propositor e crítico funcionaram (prova aceita), mas o formalizador escreveu a prova certa em 1 min e **travou 20 min**: o servidor LSP do Lean (via MCP) levou mais de 5 min para carregar o mathlib e não terminou; o agente então rodou `lean_build` com download de cache (+14 min). Ele também editou `MiniAstra.lean` sem ser pedido.
   Correção: **tirei a checagem do MCP e passei para o verificador determinístico** (`verificar.py`, ~45 s), que o próprio agente chama; o MCP ficou só para busca de lemas; `lean_build` foi proibido por flag; o prompt proíbe editar outros arquivos. O timeout virou erro tratado, não exceção.
   → Isso é exatamente o padrão 4 do estado da arte (coordenação e verificação em código, não confiadas ao agente), descoberto na prática e não só lido.
3. O Bash do propositor e do crítico foi negado porque o agente chamou o Python de formas fora do padrão permitido (`Bash(python:*)`). Ampliei para `python3`/`py`.
4. *3ª tentativa:* **pipeline funcionou de ponta a ponta**: propositor → crítico (aceitou) → formalizador → verificador (compilou, 0 `sorry`, sem axiomas extras) → juiz (fiel, confiança alta). 4 chamadas, **US$ 0,65 equivalente, 8 min**. Execução em `registro/execucoes/20261128-*-teste-impares/`. Ainda houve 1 negação de permissão (o crítico tentou PowerShell).

---

### 2026-11-28 — Execução do harness no Erdős #728 (calibração) — Igor (executado pelo agente)
**Previsão (antes):** não registrada (ver entrada anterior).
**Configuração:** `--calibracao` (web bloqueada, literatura pulada), até 3 rodadas informais e 4 tentativas de Lean, orçamento US$ 40. Execução em `registro/execucoes/20261128-170513-728/`.
**O que aconteceu (9 chamadas, 66 min, US$ 6,93 equivalentes):**
| # | papel | tempo | turnos | US$ | resultado |
|---|---|---|---|---|---|
| 1 | propositor | 12,5 min | 17 | 1,42 | "prova com lacunas" |
| 2 | crítico | 1 min | 7 | 0,22 | **defeito fatal**: o argumento de união sobre os primos grandes pode falhar; evidência numérica não é prova assintótica |
| 3 | propositor | 18 min | 36 | 1,68 | "prova com lacunas": mostrou que a rota natural (TRC sobre primos grandes) **falha estruturalmente**; evidência numérica: 100% de 19.990 casos |
| 4 | crítico | 6,5 min | 25 | 0,84 | **sem defeito fatal**, porque o texto "se rotula honestamente como incompleto" |
| 5–8 | formalizador ×4 | 26 min | 59 | 2,61 | compila; 3 lemas auxiliares **provados** (redução algébrica a binomiais, corolário de coprimalidade); `erdos_728` com 1 `sorry` nas 4 tentativas |
| 9 | juiz | 1 min | 2 | 0,15 | **"não fiel", confiança alta**: reclamou do `C < C'` acrescentado e da leitura de "ε suficientemente pequeno" |

**Achados:**
1. **O formalizador corrigiu o enunciado sozinho.** Na 1ª tentativa ele quantificou `C, C' > 0` livres; percebeu que, com `C ≥ C'`, a janela `(C log n, C' log n)` é vazia e a afirmação fica *falsa*; acrescentou `C < C'`. O gabarito da DeepMind faz o mesmo (`∀ C' > C`).
2. **Comparação com o gabarito** (`produto/problemas/728/gabarito-formal-conjectures.lean`, guardado fora do repositório durante a execução). A comparação foi feita pelo agente, não por mim:
   - ε: `∃ ε₀ > 0, ∀ ε ∈ (0, ε₀)` ≡ `∀ᶠ ε in 𝓝[>] 0`;
   - C, C': iguais;
   - `a+b−n`: o harness usa `m` com `a+b = n+m`; o gabarito usa `a+b > n + C log n` (evita a subtração truncada de ℕ); equivalentes;
   - `0 < n`: explícito no gabarito, implícito no harness (com n = 0 ou 1, `log n = 0`, e a janela fica vazia).
   → **Enunciado equivalente.** O juiz-LLM errou com "confiança alta": tratou como infidelidade uma hipótese que é exatamente a leitura correta do problema.
3. **Bug do harness:** o orquestrador registrou "argumento aceito pelo crítico" na rodada 2, embora o próprio propositor declarasse lacuna. Corrigido depois da execução: aceitar exige crítico sem defeito **e** alegação "prova completa".
4. **O agente não chegou à solução conhecida** (b = n/2, a = n/2 + O(log n)), mesmo com o modelo possivelmente tendo visto essa solução no treino. Ele achou evidência numérica forte e uma obstrução real para a rota que tentou, e declarou a lacuna em vez de fingir.
5. Muitas permissões negadas no formalizador (Bash/PowerShell fora do padrão permitido). Não impediram o resultado, mas mostram que o agente tenta sair das ferramentas que recebeu.

**Sobre a hipótese (leitura do agente; Igor confirmar):** (1) "argumentos convincentes": o propositor *não* alegou prova completa; foi honesto. (2) "pouco Lean sem `sorry`": confirmado, 1 `sorry` no principal. (3) "gargalo no enunciado": parcial; o enunciado saiu fiel, o gargalo foi a matemática (o lema que falta). (4) "aceitar compilou como provado": o verificador impediu isso, mas o *juiz* errou no sentido oposto (rejeitou um enunciado correto), e eu não teria como saber sem o gabarito.
