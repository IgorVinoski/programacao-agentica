Problema:

# Erdős #728

Fonte do texto: docstring de `FormalConjectures/ErdosProblems/728.lean` (google-deepmind/formal-conjectures, Apache 2.0), só o enunciado, sem a parte que descreve a solução.

Let $\varepsilon$ be sufficiently small and $C, C' > 0$. Are there integers $a, b, n$ such that
$$a, b > \varepsilon n\quad a!\, b! \mid n!\, (a + b - n)!,$$
and
$$C \log n < a + b - n < C' \log n ?$$


Escreva o argumento em `registro/execucoes/20261128-170513-728/informal.md` (sobrescreva).

A versão anterior foi REJEITADA pelo crítico:
Baseado na leitura completa do argumento: a redução (Lemas 1–2) é álgebra correta e verificável, o Lema 3 (primos grandes, condição local) e o Lema 4 (primos pequenos via CRT) são mecanismos padrão plausíveis — mas o próprio documento identifica e nomeia explicitamente o ponto que não fecha: a Seção 5 ("LACUNA"), onde é necessário combinar simultaneamente, para um mesmo $(N,a)$, a condição do Lema 3 para *todos* os primos grandes $p>k$ que dividem $\binom{N}{k}$. O texto mostra que o argumento de união/contagem ingênuo ($\sum k/p<1$) pode falhar no pior caso, e substitui a prova por uma menção vaga a um "argumento de segundo momento/densidade média sobre $N$" que não é desenvolvido nem citado com precisão (nenhum teorema específico de Erdős–Selfridge/Erdős–Graham é efetivamente aplicado ou verificado nas hipóteses do problema). A evidência numérica apresentada (169 casos com $\varepsilon=0.3$, $C\approx1$, $n\le 1195$) é apenas plausibilidade para parâmetros fixos, não uma prova assintótica válida para todo $\varepsilon$ pequeno e todo par $C<C'$ exigido pelo enunciado. Logo a etapa decisiva que estabeleceria a existência de $a,b,n$ para $n$ arbitrariamente grande não está provada — é exatamente o cerne do problema de Erdős #728, que permanece aberto na literatura, e o documento corretamente se autoclassifica como "prova com lacunas", não como prova completa.

{"defeito_fatal": true, "onde": "Seção 5 / Lema 5 (combinação simultânea das condições locais para todos os primos grandes p>k que dividem C(N,k))", "motivo": "O passo que garantiria a existência de a,b,n para n arbitrariamente grande depende de evitar simultaneamente as faixas proibidas de O((log N)^2/log log N) primos grandes; o argumento de união pode falhar (soma de k/p pode exceder 1) e o documento substitui a prova por uma menção não desenvolvida a um 'argumento de segundo momento/densidade média', sem teorema aplicado. A evidência numérica (169 casos, parâmetros fixos, n≤1195) não é prova assintótica válida para todo ε e todo C<C'. O próprio texto rotula isso como LACUNA e conclui 'prova com lacunas', confirmando que a resposta SIM não está estabelecida."}
Corrija ou mude de abordagem.