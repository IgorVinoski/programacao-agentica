Arquivo `produto/MiniAstra/MiniAstra/P728.lean` criado e verificado:

- **Compila**, sem erros.
- `erdos_728_dvd_iff_dvd_of_mul_eq_mul`, `erdos_728_choose_iff` (Lema 1 — redução algébrica `a!b!∣n!m! ↔ C(S,n)∣C(S,a)`) e `erdos_728_choose_dvd_of_coprime` (Lema 4–5 — identidade de subconjuntos / corolário de coprimalidade): **sem `sorry`, sem axiomas extras**.
- `erdos_728` (o enunciado principal, fiel ao original: `∃ ε₀>0, ∀ ε<ε₀, ∀ C,C'>0, ∃ a b n m, a+b=n+m ∧ a,b>εn ∧ a!b!∣n!m! ∧ C log n < m < C' log n`): deixado com **1 `sorry`**, exatamente no ponto que `informal.md` identifica como a lacuna real (Seção 4/6) — a via de coprimalidade via TRC não fecha em escala, e nenhum mecanismo substituto foi provado.

STATUS: com sorry em erdos_728