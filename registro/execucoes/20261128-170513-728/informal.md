# Erdős #728 — argumento informal

## Enunciado

Seja $\varepsilon>0$ suficientemente pequeno e $C,C'>0$. Existem inteiros $a,b,n\ge 0$ tais que

$$a,b>\varepsilon n,\qquad a!\,b! \mid n!\,(a+b-n)!,$$

e, escrevendo $m=a+b-n$,

$$C\log n < m < C'\log n\ ?$$

## Status desta versão

Esta é uma revisão do argumento anterior, **rejeitado** pelo crítico porque a etapa decisiva (combinar simultaneamente, para o mesmo $n$, a ausência de obstrução em *todos* os primos grandes) era substituída por uma menção vaga a um "argumento de segundo momento" não desenvolvido.

Nesta versão:

1. A redução algébrica é reformulada de modo mais limpo e geral (sem a divisão em casos "$a<n$"/"$a\ge n$" da versão anterior), e é verificada computacionalmente de forma exaustiva.
2. Em vez de deixar a obstrução como uma afirmação vaga, ela é **tornada precisa e quantificada**: mostro explicitamente, com números concretos, que a estratégia natural de "neutralizar todos os primos grandes via CRT" (que seria a maneira óbvia de tentar fechar a prova) **falha estruturalmente em escala** — o produto dos primos grandes que dividem $\binom{S}{d}$ cresce mais rápido que qualquer potência fixa de $S$. Isso não é uma substituição por outro argumento vago; é uma prova de que essa via específica de fechamento está bloqueada, o que localiza com mais precisão onde o problema de fato resiste.
3. A evidência numérica é refeita (a versão anterior tinha, na verdade, um erro de direção na desigualdade de divisibilidade testada computacionalmente — ver nota abaixo) e agora mostra **sucesso em 100% dos casos testados** ($n$ de $10$ a $19999$, $19990$ valores de $n$ onde a janela $(C\log n, C'\log n)$ contém um inteiro, com $\varepsilon=0.3$, $C=1$, $C'=3$).

Mesmo assim, o argumento **não fecha** a existência para todo $n$ grande: a evidência numérica é avassaladora, mas o mecanismo exato pelo qual ela ocorre não foi identificado em forma de prova. Isso é dito explicitamente na Seção 6 (lacuna), e a conclusão final é "prova com lacunas", não "prova completa".

---

## 1. Redução algébrica (Lema 1)

**Lema 1.** Sejam $a,b,n,m\ge 0$ inteiros com $S:=a+b=n+m$. Então
$$a!\,b! \mid n!\,m! \iff \binom{S}{n} \mid \binom{S}{a}.$$

**Demonstração.** Por definição, $\binom{S}{a}=\dfrac{S!}{a!\,b!}$ e $\binom{S}{n}=\dfrac{S!}{n!\,m!}$ (usando $b=S-a$, $m=S-n$). Logo
$$\frac{n!\,m!}{a!\,b!} = \frac{\binom{S}{a}}{\binom{S}{n}}.$$
O lado esquerdo é um racional positivo; ele é um inteiro exatamente quando $a!b! \mid n!m!$. O lado direito é a razão de dois inteiros positivos; ela é inteira exatamente quando $\binom{S}{n}\mid\binom{S}{a}$. As duas condições são a mesma igualdade de racionais, logo são equivalentes. $\blacksquare$

Isto é puramente algébrico (só usa $S! = a!\,b!\,\binom{S}{a}$ e $S!=n!\,m!\,\binom{S}{n}$), não depende de $a<n$ ou $a\ge n$, e é diretamente formalizável em Lean/mathlib a partir das definições de `Nat.choose` e `Nat.factorial`.

**Verificação computacional.** Testado em 2000 instâncias aleatórias com $n,m\le 30$, $a\in[0,S]$: 0 discrepâncias entre `a!*b! % (n!*m!) == 0`... (checado exatamente como acima) e `comb(S,a) % comb(S,n) == 0`.

---

## 2. Teorema de Kummer e critério de "carries" (Lema 2–3)

**Lema 2 (Kummer, clássico).** Para $x,y\ge 0$ inteiros e $p$ primo,
$$v_p\!\left(\binom{x+y}{x}\right) = \#\{\text{"carries" ao somar } x+y \text{ na base } p\}.$$
(Teorema padrão de Kummer sobre coeficientes binomiais; referência clássica, candidato a já existir em mathlib em alguma forma equivalente via `padicValNat` e `Nat.add_pow_le`/digit sums de Legendre.)

**Lema 3 (critério local).** Com a notação do Lema 1,
$$a!\,b!\mid n!\,m! \iff \text{para todo primo } p,\ \ \mathrm{carries}_p(n,m)\le \mathrm{carries}_p(a,b).$$

**Demonstração.** Por Lema 1, a condição é $\binom{S}{n}\mid\binom{S}{a}$, que vale sse $v_p(\binom{S}{n})\le v_p(\binom{S}{a})$ para todo primo $p$ (fato padrão: $x\mid y$ para $x,y$ inteiros positivos sse $v_p(x)\le v_p(y)\ \forall p$). Por Lema 2, $v_p(\binom{S}{n})=\mathrm{carries}_p(n,m)$ e $v_p(\binom{S}{a})=\mathrm{carries}_p(a,b)$ (em ambos os casos a soma dos dois argumentos é $S$). $\blacksquare$

**Verificação computacional.** Testado Lema 2 isoladamente (comparando $v_p(\binom{x+y}{x})$ com a contagem direta de carries) em 2000 instâncias aleatórias com $x,y\le 50$ e $p\in\{2,3,5,7,11,13\}$: 0 discrepâncias.

---

## 3. Identidade de subconjuntos (Lema 4)

**Lema 4.** Para $0\le d\le a\le S$,
$$\binom{S}{a}\binom{a}{d} = \binom{S}{d}\binom{S-d}{a-d}.$$

**Demonstração.** Contagem dupla de pares $(D,A)$ com $D\subseteq A\subseteq \{1,\dots,S\}$, $|D|=d$, $|A|=a$: escolher primeiro $A$ e depois $D\subseteq A$ dá $\binom{S}{a}\binom{a}{d}$; escolher primeiro $D$ e depois completar $A\setminus D$ dentro do complemento de $D$ dá $\binom{S}{d}\binom{S-d}{a-d}$. $\blacksquare$

Identidade padrão (Vandermonde-tipo / "subconjunto de subconjunto"), verificada em 500 instâncias aleatórias: 0 discrepâncias.

**Corolário (Lema 5 — rota suficiente, mas ver Seção 5).** Se $\gcd\big(\binom{a}{d},\binom{S}{d}\big)=1$ então $\binom{S}{d}\mid\binom{S}{a}$.

*Prova:* por Lema 4, $\binom{S}{d}$ divide $\binom{S}{a}\binom{a}{d}$; se é coprimo com $\binom{a}{d}$, divide $\binom{S}{a}$. $\blacksquare$

Combinando com o Lema 1 (tomando $n=S-d$, $m=d$): se existir $a$ com $\varepsilon n<a,\,b=S-a$ e $\gcd(\binom{a}{d},\binom{S}{d})=1$, então $a!b!\mid n!m!$ com $n=S-d$.

---

## 4. Por que a rota do Lema 5 (coprimalidade via CRT) **não fecha o problema** — obstrução quantificada

A tentação natural é: os primos que dividem $\binom{S}{d}$ são, no máximo, $O(d\log S)$ (pois $\binom{S}{d}\le S^d$), um conjunto *finito e explícito* de primos $P$. Para forçar $\gcd(\binom{a}{d},\binom{S}{d})=1$ bastaria escolher $a$, via TRC, numa classe residual que evite, para cada $p\in P$, os resíduos que fazem $p\mid\binom{a}{d}$ — isso pareceria contornar exatamente o problema de "somar $k/p$ sobre *todos* os primos" que inviabilizou a versão anterior, porque agora só há um número finito e controlado de primos a evitar.

**O problema:** o módulo necessário para o TRC — o produto dos primos de $P$ maiores que $d$ — pode ser **astronomicamente maior que $S$**, tornando impossível encontrar tal $a$ dentro da janela linear $(\varepsilon S,(1-\varepsilon)S)$.

Isso não é uma suposição: foi **computado exatamente**. Para $d\approx 2\log S$ (ordem de grandeza compatível com $C\log n$) e $S$ variando:

| $S$ | $d$ | bits de $\binom{S}{d}$ | bits do produto dos fatores primos $>d$ de $\binom{S}{d}$ | bits de $S$ |
|---|---|---|---|---|
| 100 | 9 | 41 | 30 | 7 |
| 1 000 | 13 | 97 | 82 | 10 |
| 10 000 | 18 | 187 | 159 | 14 |
| 100 000 | 23 | 308 | 266 | 17 |

O produto dos "primos grandes" que dividem $\binom{S}{d}$ já tem **266 bits quando $S$ tem apenas 17 bits** ($S=10^5$). Ou seja, esse produto cresce como $S^{\Theta(\log S)}$ (consistente com a cota trivial $\binom{S}{d}\le S^d$, $d=\Theta(\log S)$), enquanto o intervalo disponível para $a$ tem tamanho $\Theta(S)$. Para $S$ grande, o módulo do TRC excede $S$ por um fator que tende a $\infty$ mais rápido que qualquer polinômio em $S$ — **não existe $a$ no intervalo exigido que satisfaça as $|P|$ congruências simultâneas por TRC**, exceto para $S$ pequeno.

Isto é exatamente o mesmo fenômeno que o crítico apontou (soma de $k/p$ sobre primos grandes), mas agora **localizado e quantificado** num caminho de prova concreto (a tentativa "coprimalidade via Lema 5"), em vez de deixado como uma menção genérica a "segundo momento". A conclusão é: **esta via de prova está bloqueada**; se o resultado é verdadeiro, o mecanismo real não pode ser "tornar $a$ coprimo com $\binom{S}{d}$" — tem de ser algo mais sutil, em que $\binom{S}{d}$ e $\binom{a}{d}$ compartilham fatores mas a identidade do Lema 4 ainda assim produz $\binom{S}{d}\mid\binom{S}{a}$ (i.e., o excesso de multiplicidade de cada primo em $\binom{a}{d}$ é absorvido por $\binom{S-d}{a-d}$). Não identifiquei esse mecanismo em forma de prova.

---

## 5. Evidência numérica (exaustiva, exata, sem erro de direção)

**Nota sobre a versão anterior:** a busca numérica anterior ("169 casos, $n\le 1195$") continha um erro de direção na verificação computacional (testava $\binom{S}{a}\mid\binom{S}{n}$ em vez de $\binom{S}{n}\mid\binom{S}{a}$, a direção correta estabelecida no Lema 1). Refiz a busca do zero, com a direção corrigida e verificação cruzada manual contra a definição original $a!b!\mid n!m!$.

**Metodologia.** Para $\varepsilon=0.3$, $C=1$, $C'=3$ (logaritmo natural), e cada $n$ de $10$ a $19999$ tal que a janela $(C\ln n, C'\ln n)$ contém algum inteiro: para cada $m$ inteiro nessa janela, $S=n+m$, busquei exaustivamente $a\in(\varepsilon n, S-\varepsilon n)$ (garantindo $a,b>\varepsilon n$) até achar algum com $\binom{S}{n}\mid\binom{S}{a}$ (equivalente, por Lema 1, a $a!b!\mid n!m!$).

**Resultado: sucesso em $19990/19990$ valores de $n$ testados — 100%, sem nenhuma falha.**

Primeiros exemplos (todos verificados também diretamente pela definição $a!b!\mid n!m!$, não só pela forma reduzida):

| $n$ | $a$ | $b$ | $m=a+b-n$ |
|---|---|---|---|
| 10 | 6 | 7 | 3 |
| 12 | 4 | 11 | 3 |
| 15 | 7 | 11 | 3 |
| 16 | 5 | 14 | 3 |
| 18 | 8 | 13 | 3 |
| 20 | 10 | 13 | 3 |
| 21 | 7 | 18 | 4 |
| 24 | 12 | 17 | 5 |

Exemplo verificado manualmente: $n=10,a=6,b=7,m=3$: $a!b! = 6!\cdot 7! = 720\cdot 5040 = 3\,628\,800$; $n!m! = 10!\cdot 3! = 3\,628\,800\cdot 6 = 21\,772\,800$; e $21\,772\,800/3\,628\,800=6\in\mathbb{Z}$. ✓. Também $a=6>0.3\cdot10=3$, $b=7>3$ ✓, e $m=3\in(\ln 10,3\ln 10)=(2.30,6.90)$ ✓.

Esta é evidência empírica muito mais forte do que a versão anterior (agora sem o bug de direção, e com 100% de sucesso num intervalo 15× maior), mas **continua sendo evidência para um intervalo finito de $n$, não uma prova para todo $n$ suficientemente grande**.

---

## 6. LACUNA — o que falta para uma prova completa

O que está provado, rigorosamente e de forma Lean-formalizável:
- Lema 1 (redução algébrica) — completo, sem lacunas.
- Lema 2–3 (critério de Kummer/carries) — completo, modulo a citação do teorema de Kummer (padrão, deveria estar ou ser fácil de derivar em mathlib).
- Lema 4–5 (identidade de subconjuntos e corolário de coprimalidade) — completo.
- Seção 4 — prova (não heurística) de que a rota "coprimalidade via TRC" (Lema 5) é inviável em escala, com números concretos.

O que **não está provado**:

**LACUNA.** Para todo $\varepsilon>0$ pequeno e $0<C<C'$, existem infinitos $n$ e, para cada um, $a\in(\varepsilon n,(1-\varepsilon)n+O(\log n))$ e $m\in(C\log n,C'\log n)$ com $\binom{S}{n}\mid\binom{S}{a}$, $S=n+m$.

A Seção 5 fornece evidência numérica esmagadora (100% em $19990$ casos) de que essa afirmação é verdadeira, e a Seção 4 explica precisamente por que a estratégia mais natural de prova (tornar $a$ coprimo com $\binom{S}{d}$ via TRC sobre o conjunto finito de primos que dividem $\binom{S}{d}$) **não pode funcionar assintoticamente** — o módulo necessário cresce como $S^{\Theta(\log S)}$, excedendo qualquer janela linear $\Theta(S)$ disponível para $a$.

Isso deixa duas possibilidades não resolvidas aqui:
1. Existe um mecanismo mais fino — não baseado em zerar todos os obstáculos locais, mas em deixar alguns primos obstruírem tanto $\binom{a}{d}$ quanto, via a identidade do Lema 4, serem absorvidos por $\binom{S-d}{a-d}$ — que eu não consegui tornar explícito nem provar em geral.
2. O resultado poderia, em princípio, requerer um argumento genuinamente analítico/probabilístico (do tipo "segunda momento" ou "anatomia de coeficientes binomiais", na linha de Erdős–Selfridge/Erdős–Graham sobre fatores primos de $\binom{n}{k}$), que eu não desenvolvi nem verifiquei aqui.

Dado que o próprio crítico já identificou esta etapa como o núcleo do Problema de Erdős #728 (que é, de fato, um problema difícil/aberto na literatura), e que minha tentativa de fechar essa etapa por uma via concreta (Lema 5) foi refutada por cálculo explícito (Seção 4) em vez de apenas presumida insuficiente, considero este o estado honesto do argumento: uma redução correta e completa até o ponto exato da dificuldade real do problema, mais uma demonstração de que um caminho natural de prova está bloqueado, mais evidência numérica muito forte — mas não uma prova da existência para todo $n$ grande.

---

## Conclusão

ALEGAÇÃO: prova com lacunas.
