# Teste do pipeline: soma dos n primeiros ímpares é n²

## Enunciado

Para todo natural $n$:
$$\sum_{i=0}^{n-1} (2i+1) = n^2.$$

(Convenção: quando $n = 0$, a soma é vazia e vale $0 = 0^2$.)

## Estratégia

Indução matemática em $n$, sobre a proposição
$$P(n) : \sum_{i=0}^{n-1}(2i+1) = n^2.$$

## Lema 1 (Caso base)

$P(0)$ vale.

**Prova.** Para $n=0$, o somatório $\sum_{i=0}^{-1}(2i+1)$ é uma soma vazia (o intervalo de índices $\{0,\dots,n-1\}$ é vazio), logo vale $0$. E $0^2 = 0$. Logo ambos os lados são iguais a $0$, e $P(0)$ vale. $\blacksquare$

## Lema 2 (Passo indutivo)

Para todo natural $n$, se $P(n)$ vale então $P(n+1)$ vale.

**Prova.** Suponha a hipótese de indução (HI):
$$\sum_{i=0}^{n-1}(2i+1) = n^2.$$

Queremos mostrar
$$\sum_{i=0}^{n}(2i+1) = (n+1)^2.$$

Como a soma até índice $n$ (exclusive $n+1$) é a soma até índice $n-1$ mais o termo adicional com $i=n$:
$$\sum_{i=0}^{n}(2i+1) = \left(\sum_{i=0}^{n-1}(2i+1)\right) + (2n+1).$$

Aplicando HI ao primeiro termo:
$$\sum_{i=0}^{n}(2i+1) = n^2 + (2n+1).$$

E por identidade algébrica elementar (binômio de Newton / expansão de quadrado):
$$n^2 + 2n + 1 = (n+1)^2.$$

Logo $\sum_{i=0}^{n}(2i+1) = (n+1)^2$, ou seja, $P(n+1)$ vale. $\blacksquare$

## Teorema

Para todo natural $n$, $\sum_{i=0}^{n-1}(2i+1) = n^2$.

**Prova.** Pelo Lema 1, $P(0)$ vale. Pelo Lema 2, $P(n) \implies P(n+1)$ para todo $n$. Pelo princípio de indução matemática sobre os números naturais, $P(n)$ vale para todo $n \in \mathbb{N}$. $\blacksquare$

## Observações para formalização em Lean 4 + mathlib

- A soma $\sum_{i=0}^{n-1}(2i+1)$ corresponde a `Finset.sum (Finset.range n) (fun i => 2*i + 1)`.
- O enunciado completo em Lean seria algo como:
  ```lean
  theorem sum_odd_eq_sq (n : ℕ) :
      ∑ i ∈ Finset.range n, (2 * i + 1) = n ^ 2 := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [Finset.sum_range_succ, ih]
      ring
  ```
- O Lema 1 corresponde ao caso `zero` (`Finset.sum_range_zero` / `simp`).
- O Lema 2 corresponde ao caso `succ`, usando `Finset.sum_range_succ` para separar o último termo e depois a hipótese de indução `ih`, seguido de `ring` para a identidade algébrica $n^2 + (2n+1) = (n+1)^2$.
- Não há lacunas: a prova é elementar, construtiva e todos os passos (soma vazia, separação do último termo de um `Finset.range`, identidade algébrica) são diretamente suportados por lemas padrão de `mathlib` (`Finset.sum_range_zero`, `Finset.sum_range_succ`, `ring`).

ALEGAÇÃO: prova completa
