Prova por indução escrita em `registro/execucoes/20261128-165710-teste-impares/informal.md`: caso base trivial ($n=0$) e passo indutivo via separação do último termo ($\sum_{i=0}^{n}(2i+1) = n^2+(2n+1)=(n+1)^2$). Sem lacunas; incluí mapeamento direto para `Finset.sum_range_succ` + `ring` para a formalização em Lean.

ALEGAÇÃO: prova completa