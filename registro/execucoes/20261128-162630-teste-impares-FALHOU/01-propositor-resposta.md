Prova por indução escrita em `registro/execucoes/20261128-162630-teste-impares/informal.md`: caso base ($n=0$, soma vazia = 0), passo indutivo (separa o último termo via `Finset.sum_range_succ`, aplica HI, e `ring`/binômio para $n^2+2n+1=(n+1)^2$), com mapeamento direto para Lean 4 + mathlib. É elementar e sem lacunas.

ALEGAÇÃO: prova completa