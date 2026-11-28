# Apresentação (5 min): roteiro

Segue a ordem sugerida no enunciado (seção 6). Os tempos somam 5 min. Resultados do #728 em `registro/execucoes/20261128-170513-728/`.

## 1. Curiosidade e hipótese (40 s)
- 2026: a IA começa a resolver problemas de Erdős; Fermat formalizado em Lean por agentes (Anthropic, set/2026).
- O fluxo é sempre o mesmo: **modelo propõe → Lean verifica → humano decide se confia**.
- Pergunta: *quando o Lean diz que compila, o que eu realmente consigo afirmar?*
- Hipótese (15/11): os argumentos vão parecer convincentes, quase nada vira Lean sem `sorry`, o gargalo é formalizar o **enunciado**, e eu vou aceitar "compilou" como "provado".

## 2. Cenário e o que construímos (70 s)
- Pesquisadora cética: "quero saber o que está verificado e o que é só conversa".
- Diagrama do mini-Astra, com 5 papéis + verificador determinístico:
  `literatura → propositor ⇄ crítico → formalizador ⇄ verificador → juiz → relatório`
- Cada papel é um `claude -p` com ferramentas próprias; **a coordenação está em Python**, não no prompt.
- No modo calibração, a web é bloqueada **por flag**, para o agente não ler a solução.
- Mostrar 10 linhas do `orquestrador.py` (o laço formalizador ⇄ verificador).

## 3. O que aconteceu (90 s)
- **Antes da matemática, a infraestrutura:** 3 falhas num problema trivial.
  - o `.cmd` do Windows cortava as flags de permissão;
  - o servidor do Lean via MCP levava mais de 5 min; o agente "resolveu" disparando um build de 14 min;
  - correção: verificação no código (~45 s); o mesmo problema passou em 2 turnos e US$ 0,65.
- **#728 (66 min, 9 agentes, US$ 6,93):** o propositor disse "prova com lacunas" duas vezes (honesto!); o crítico derrubou a 1ª; o Lean compila com **1 `sorry`** no teorema principal; 3 lemas auxiliares provados.
- O formalizador **corrigiu o enunciado sozinho** (com C ≥ C' a afirmação fica falsa; acrescentou C < C').
- **Comparação com o gabarito da DeepMind:** os enunciados são **equivalentes**, mas o juiz-LLM disse "**não fiel**, confiança alta". Foi um falso negativo.

## 4. O que aprendemos que não esperávamos (60 s)
- Dar **mais** ferramentas ao agente piorou o resultado; tirar responsabilidade dele e pôr no código resolveu. Eu tinha lido isso no estado da arte; só entendi quando aconteceu.
- O site oficial mostra uma versão **trivial** do #728: o risco de fidelidade começa antes do Lean.
- O verificador me protegeu de aceitar "compilou = provado", mas o **juiz automático errou no sentido oposto**. Um selo automático substitui a leitura humana, seja ele positivo ou negativo.
- Bug meu: o crítico "aceitou" um argumento que se dizia incompleto. A regra de parada também precisa ser verificada.

## 5. Recado para quem for começar (40 s)
- Comece por um problema trivial para testar o pipeline; os bugs são de encanamento, não de matemática.
- Coloque a verificação e os limites no código desde o dia 1.
- "Compilou" diz que a prova prova *o enunciado em Lean*. Se ele é o problema, só a sua leitura diz.
- Escreva as previsões antes. Eu pulei, e isso limita o que posso afirmar.

## Demo (opcional, se sobrar tempo)
```powershell
python produto/harness/verificar.py produto/harness/testes/ComSorry.lean com_sorry
```
Mostra o verificador rejeitando um `sorry` (~45 s).
