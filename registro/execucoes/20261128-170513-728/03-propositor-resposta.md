## Resumo

Reescrevi `registro/execucoes/20261128-170513-728/informal.md` com uma abordagem diferente da anterior, investigando computacionalmente antes de escrever:

1. **Redução algébrica mais limpa** (Lema 1): $a!b!\mid n!m! \iff \binom{S}{n}\mid\binom{S}{a}$, válida sem casos, verificada exaustivamente.
2. **Critério de Kummer/carries** (Lemas 2–3), verificado computacionalmente.
3. **Identidade de subconjuntos** $\binom{S}{a}\binom{a}{d}=\binom{S}{d}\binom{S-d}{a-d}$ (Lema 4) e um corolário de coprimalidade (Lema 5) como tentativa de fechar a lacuna via TRC sobre o conjunto finito de primos de $\binom{S}{d}$.
4. **Refutei essa própria tentativa com números concretos**: calculei que o produto dos fatores primos grandes de $\binom{S}{d}$ (com $d\sim\log S$) já tem 266 bits quando $S$ tem 17 bits ($S=10^5$) — ou seja, cresce como $S^{\Theta(\log S)}$, inviabilizando o TRC em qualquer janela linear para $a$. Isso substitui a menção vaga a "segundo momento" da versão rejeitada por uma demonstração explícita de que essa via específica está bloqueada.
5. **Descobri e corrigi um bug de direção** na busca numérica anterior (testava a desigualdade de divisibilidade ao contrário). Com a direção correta, a busca exaustiva deu **100% de sucesso em 19990 valores de $n$** (10 a 19999), muito mais forte que os "169 casos" anteriores — mas ainda é evidência finita, não prova para todo $n$.

A lacuna central (existência para $n$ arbitrariamente grande) permanece honestamente marcada como não resolvida, agora localizada com mais precisão do que antes.

ALEGAÇÃO: prova com lacunas.