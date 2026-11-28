Revisei o arquivo e o `informal.md`. Confirmei rodando o verificador: compila, 1 `sorry`, `erdos_728` com `sorryAx` como axioma extra — igual ao reportado.

Não vou tentar "fechar" esse `sorry` fabricando uma prova, porque não existe uma prova genuína disponível aqui, e inventar uma seria mentir (proibido). Analisei se havia algum atalho trivial que o argumento informal tivesse perdido:

- A existência é por `(a,b,n,m)`, não "para todo n" — mas como `C,C'` são escolhidos livremente depois de `ε` (podendo ter `C' - C` arbitrariamente pequeno), o `n` necessário para a janela `(C log n, C' log n)` conter um inteiro é forçosamente grande, e nesse regime `m = a+b-n = Θ(log n)` enquanto `a, b > εn` exige `a,b = Θ(n)`. Não há como tomar `a = n, b = m` (ou qualquer variação por constante) porque `b` ficaria da ordem de `log n`, muito menor que `εn`.
- Isso confirma exatamente o núcleo do problema identificado na Seção 4 do `informal.md`: a rota natural (tornar `a` coprimo com `C(S,d)` via TRC sobre os primos grandes) falha estruturalmente em escala — o módulo necessário cresce como `S^Θ(log S)`, muito além de qualquer janela linear `Θ(S)` disponível para `a`. Não há mecanismo alternativo provado.

Os lemas realmente demonstráveis (redução algébrica `erdos_728_choose_iff` e o corolário de coprimalidade `erdos_728_choose_dvd_of_coprime`) já estão provados sem `sorry` no arquivo. O enunciado de `erdos_728` está fiel ao problema original (incluindo a correção necessária `C < C'`, documentada no comentário, sem a qual o enunciado seria simplesmente falso para quaisquer `a,b,n,m`). Não alterei o arquivo porque fazê-lo exigiria ou fraquear o enunciado ou fabricar uma prova falsa — ambos proibidos.

STATUS: com sorry em erdos_728