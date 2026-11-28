## Resumo

Investiguei o problema #728 (divisibilidade $a!b! \mid n!(a+b-n)!$ com $a,b>\varepsilon n$ e $a+b-n \in (C\log n, C'\log n)$) combinando álgebra exata e busca computacional.

**Principais achados:**
1. **Redução algébrica exata** (sem lacuna): com $k=a+b-n$ e $N=a+b=n+k$, a condição $a!b!\mid n!k!$ equivale exatamente a $\binom{N}{k}\mid\binom{N}{a}$ — uma identidade de fatoriais/binomiais pura.
2. **Mecanismo de Kummer** (sem lacuna): consegui um critério local limpo e provado para quando um primo "grande" ($p>k$) que divide $\binom{N}{k}$ também divide $\binom{N}{a}$ — essencialmente o mesmo truque de Erdős na prova do postulado de Bertrand.
3. **Primos pequenos** ($p\le k$): controláveis totalmente via Teorema Chinês dos Restos + Kummer.
4. **Lacuna real**: combinar simultaneamente a condição local para *todos* os primos grandes que dividem $\binom{N}{k}$ exige um argumento de densidade/segundo momento sobre $N$ que não fechei com rigor completo — embora testes computacionais exaustivos (169/169 casos com $n$ até ~1200, $k\approx\log n$) confirmem fortemente que a construção funciona na prática.

O argumento completo, estruturado em lemas numerados (prontos para tentativa de formalização em Lean), está em `registro/execucoes/20261128-170513-728/informal.md`.

ALEGAÇÃO: prova com lacunas