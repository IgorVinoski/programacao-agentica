Problema original:

# Erdős #728

Fonte do texto: docstring de `FormalConjectures/ErdosProblems/728.lean` (google-deepmind/formal-conjectures, Apache 2.0), só o enunciado, sem a parte que descreve a solução.

Let $\varepsilon$ be sufficiently small and $C, C' > 0$. Are there integers $a, b, n$ such that
$$a, b > \varepsilon n\quad a!\, b! \mid n!\, (a + b - n)!,$$
and
$$C \log n < a + b - n < C' \log n ?$$


Arquivo Lean: `produto/MiniAstra/MiniAstra/P728.lean` (crie ou edite). Teorema principal: `erdos_728`. Siga o argumento em `registro/execucoes/20261128-170513-728/informal.md`.

O verificador determinístico REJEITOU a versão atual:
### Verificação de `C:\dev\programacao-agentica\produto\MiniAstra\MiniAstra\P728.lean`
- Compilou: sim
- `sorry`: 1
- `erdos_728`: axiomas extras: sorryAx
- Verificado sem ressalvas: **não**
- Fidelidade do enunciado: NÃO VERIFICADA (julgamento humano)
- Tempo: 14.7 s
Corrija. Não enfraqueça o enunciado para fazer passar.