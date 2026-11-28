import Mathlib

/-!
# Erdős Problem 728

Fonte do enunciado: docstring de `FormalConjectures/ErdosProblems/728.lean`
(google-deepmind/formal-conjectures, Apache 2.0).

> Let `ε` be sufficiently small and `C, C' > 0`. Are there integers `a, b, n` such that
> `a, b > εn`, `a! b! ∣ n! (a + b - n)!`, and `C log n < a + b - n < C' log n`?

Seguimos o argumento informal em `registro/execucoes/20261128-170513-728/informal.md`.
Esse argumento prova de forma completa a redução algébrica (Lema 1, aqui
`erdos_728_choose_iff`) e a identidade de subconjuntos / corolário de coprimalidade
(Lema 4–5, aqui `erdos_728_choose_dvd_of_coprime`), mas **não** fecha a existência para
todo `n` grande: a Seção 4 do argumento mostra que a rota natural de fechamento
("tornar `a` coprimo com `C(S,d)` via TRC sobre os primos grandes") falha
estruturalmente em escala, e a Seção 6 deixa isso explicitamente como lacuna, apesar
de evidência numérica exaustiva (100% em `19990` casos testados). Por isso o teorema
principal `erdos_728` abaixo é deixado com `sorry`.
-/

/-- Passo algébrico auxiliar: se `C * X = D * Y` com `X, D > 0`, então
`X ∣ Y ↔ D ∣ C`. Usado para transportar divisibilidade de fatoriais para
divisibilidade de coeficientes binomiais (Lema 1). -/
theorem erdos_728_dvd_iff_dvd_of_mul_eq_mul {C X D Y : ℕ} (hX : 0 < X) (hD : 0 < D)
    (heq : C * X = D * Y) : X ∣ Y ↔ D ∣ C := by
  constructor
  · rintro ⟨k, hk⟩
    subst hk
    have h1 : X * C = X * (D * k) := by rw [mul_comm X C, heq]; ring
    exact ⟨k, Nat.eq_of_mul_eq_mul_left hX h1⟩
  · rintro ⟨k, hk⟩
    subst hk
    have h1 : D * (k * X) = D * Y := by rw [← mul_assoc]; exact heq
    exact ⟨k, by rw [← Nat.eq_of_mul_eq_mul_left hD h1]; ring⟩

/-- **Lema 1** (redução algébrica). Com `S = a + b = n + m`,
`a! b! ∣ n! m! ↔ C(S, n) ∣ C(S, a)`. -/
theorem erdos_728_choose_iff {S a n : ℕ} (ha : a ≤ S) (hn : n ≤ S) :
    a.factorial * (S - a).factorial ∣ n.factorial * (S - n).factorial ↔
      S.choose n ∣ S.choose a := by
  have eq1 : S.choose a * (a.factorial * (S - a).factorial) = S.factorial := by
    rw [← mul_assoc]; exact Nat.choose_mul_factorial_mul_factorial ha
  have eq2 : S.choose n * (n.factorial * (S - n).factorial) = S.factorial := by
    rw [← mul_assoc]; exact Nat.choose_mul_factorial_mul_factorial hn
  have heq : S.choose a * (a.factorial * (S - a).factorial)
      = S.choose n * (n.factorial * (S - n).factorial) := by rw [eq1, eq2]
  exact erdos_728_dvd_iff_dvd_of_mul_eq_mul
    (Nat.mul_pos (Nat.factorial_pos a) (Nat.factorial_pos (S - a))) (Nat.choose_pos hn) heq

/-- **Lema 4–5** (identidade de subconjuntos e corolário de coprimalidade). Se
`d ≤ a` e `C(a, d)` é coprimo com `C(S, d)`, então `C(S, d) ∣ C(S, a)`. -/
theorem erdos_728_choose_dvd_of_coprime {S a d : ℕ} (hd : d ≤ a)
    (hcop : Nat.Coprime (a.choose d) (S.choose d)) : S.choose d ∣ S.choose a := by
  have hmul : S.choose a * a.choose d = S.choose d * (S - d).choose (a - d) := Nat.choose_mul hd
  have hdvd : S.choose d ∣ S.choose a * a.choose d := ⟨(S - d).choose (a - d), hmul⟩
  exact (Nat.Coprime.dvd_mul_right hcop.symm).mp hdvd

/-- Erdős Problem 728. Seja `ε` suficientemente pequeno e `C, C' > 0`. Existem
inteiros `a, b, n` tais que `a, b > εn`, `a! b! ∣ n! (a + b - n)!`, e
`C log n < a + b - n < C' log n`?

Formalizamos `m := a + b - n` através da equação `a + b = n + m` (válida exatamente
quando `a + b ≥ n`, caso em que `(a + b - n)!` tem sentido), e "`ε` suficientemente
pequeno" como a existência de um limiar `ε₀ > 0` abaixo do qual a afirmação vale para
todo `ε`.

**Correção necessária em relação a uma tentativa anterior:** quantificar `C, C' > 0`
de forma totalmente independente (sem exigir `C < C'`) torna o enunciado *falso*, não
apenas difícil de provar: como `Real.log n ≥ 0` para todo `n : ℕ` (e `Real.log n = 0`
exatamente quando `n = 0` ou `n = 1`), a condição `C log n < m < C' log n` só pode ser
satisfeita por algum `m` quando `C log n < C' log n`; se `C ≥ C'` isso falha para todo
`n` (incluindo `n = 0, 1`, onde ambos os lados são `0`, exigindo `0 < m < 0`). Ou seja,
tomando por exemplo `C = 2, C' = 1`, não existe nenhum `a, b, n, m` satisfazendo as
condições, para nenhum `ε`. A janela `(C log n, C' log n)` só é não-vazia (para `n`
grande) quando `C < C'`; essa é a leitura matematicamente correta de "`C log n <
a + b - n < C' log n`" e a única para a qual a pergunta original faz sentido. Por isso
adicionamos a hipótese `C < C'` (que já implica `0 < C'` a partir de `0 < C`). -/
theorem erdos_728 :
    ∃ ε₀ : ℝ, 0 < ε₀ ∧
      ∀ ε : ℝ, 0 < ε → ε < ε₀ →
        ∀ C C' : ℝ, 0 < C → C < C' →
          ∃ a b n m : ℕ, a + b = n + m ∧
            ε * (n : ℝ) < (a : ℝ) ∧ ε * (n : ℝ) < (b : ℝ) ∧
            a.factorial * b.factorial ∣ n.factorial * m.factorial ∧
            C * Real.log n < (m : ℝ) ∧ (m : ℝ) < C' * Real.log n := by
  -- LACUNA: a redução algébrica (`erdos_728_choose_iff`) e o corolário de
  -- coprimalidade (`erdos_728_choose_dvd_of_coprime`) estão provados acima, mas o
  -- argumento informal mostra (Seção 4 de `informal.md`) que a rota natural para
  -- obter `a` a partir deles — tornar `C(a,d)` coprimo com `C(S,d)` via TRC sobre o
  -- conjunto finito de primos grandes que dividem `C(S,d)` — falha estruturalmente
  -- em escala (o módulo necessário cresce como `S^Θ(log S)`, excedendo qualquer
  -- janela linear disponível para `a`). O mecanismo real pelo qual a existência
  -- valeria (evidenciada numericamente em 100% de 19990 casos) não foi identificado
  -- em forma de prova.
  sorry
