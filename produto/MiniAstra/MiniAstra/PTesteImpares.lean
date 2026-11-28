import Mathlib

/-- A soma dos `n` primeiros números ímpares é `n^2`. -/
theorem soma_impares (n : ℕ) : (∑ i ∈ Finset.range n, (2 * i + 1)) = n ^ 2 := by
  induction n with
  | zero => rfl
  | succ n ih => rw [Finset.sum_range_succ, ih]; ring
