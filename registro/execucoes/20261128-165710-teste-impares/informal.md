# Teste do pipeline: soma dos n primeiros ímpares

## Enunciado

Para todo natural $n$,
$$\sum_{i=0}^{n-1} (2i+1) = n^2.$$

(Convenção: soma vazia quando $n=0$ vale $0$, e $0^2=0$, caso base consistente.)

## Estratégia

Prova por indução em $n$, forma padrão para identidades de somatórios finitos sobre $\mathbb{N}$.

## Lema 1 (caso base)

Para $n=0$: $\sum_{i=0}^{-1}(2i+1) = 0$ (soma vazia) e $0^2 = 0$. Logo a identidade vale para $n=0$.

**Demonstração:** direta pela definição de somatório vazio.

## Lema 2 (passo indutivo)

Se $\sum_{i=0}^{n-1}(2i+1) = n^2$ para algum $n \in \mathbb{N}$, então
$$\sum_{i=0}^{n}(2i+1) = (n+1)^2.$$

**Demonstração:**
$$\sum_{i=0}^{n}(2i+1) = \left(\sum_{i=0}^{n-1}(2i+1)\right) + (2n+1)$$
pela definição recursiva de somatório finito (separar o último termo, índice $i=n$).

Usando a hipótese de indução, o primeiro termo é $n^2$. Logo:
$$\sum_{i=0}^{n}(2i+1) = n^2 + (2n+1) = n^2 + 2n + 1 = (n+1)^2,$$
onde a última igualdade é a expansão algébrica padrão do quadrado de um binômio, válida em $\mathbb{N}$ (ou em qualquer anel comutativo).

## Teorema

Para todo $n \in \mathbb{N}$, $\sum_{i=0}^{n-1}(2i+1) = n^2$.

**Demonstração:** Por indução em $n$, usando o Lema 1 como caso base e o Lema 2 como passo indutivo. Pelo princípio de indução em $\mathbb{N}$, a identidade vale para todo $n$. $\blacksquare$

## Verificação computacional (casos pequenos)

Checagem de sanidade para $n=0,\dots,10$:

| $n$ | soma dos primeiros $n$ ímpares | $n^2$ |
|---|---|---|
| 0 | 0 | 0 |
| 1 | 1 | 1 |
| 2 | 1+3=4 | 4 |
| 3 | 1+3+5=9 | 9 |
| 4 | 1+3+5+7=16 | 16 |
| 5 | 1+3+5+7+9=25 | 25 |

Padrão confirma a identidade; não substitui a prova por indução acima, apenas corrobora.

## Notas para formalização em Lean 4 + mathlib

- Enunciado natural em Lean: `∀ n : ℕ, (∑ i in Finset.range n, (2*i+1)) = n^2`.
- O Lema 2 corresponde diretamente a `Finset.sum_range_succ`, que dá
  `∑ i in Finset.range (n+1), f i = (∑ i in Finset.range n, f i) + f n`.
- O passo algébrico final ($n^2+2n+1=(n+1)^2$) é fechado por `ring` ou `omega` (sobre `ℕ`, `ring` funciona pois não há subtração).
- Prova Lean esperada: `induction n with | zero => rfl | succ n ih => rw [Finset.sum_range_succ, ih]; ring` (ajustes de sintaxe podem variar).
- Não há lacunas: todos os passos são elementares e diretamente mecanizáveis.

## LACUNAS

Nenhuma. Todos os passos são justificados por definição de somatório finito, hipótese de indução e álgebra elementar em $\mathbb{N}$.

ALEGAÇÃO: prova completa
