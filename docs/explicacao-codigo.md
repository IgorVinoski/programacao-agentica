# Como o harness funciona (para explicar no checkpoint)

São dois arquivos: `produto/harness/verificar.py`, o **juiz sem IA**, e `produto/harness/orquestrador.py`, o **gerente que chama os agentes**. Mais cinco prompts em `produto/harness/papeis/`.

## A ideia em uma frase

> O LLM **propõe**; o **código** decide quem roda, quando parar e se está certo.

Os sistemas sérios de 2026 seguem a mesma regra (FLT da Anthropic, LeanMarathon, ICML AI4Math). Eu cheguei a ela por erro: quando deixei o agente checar o Lean sozinho, ele gastou 20 min num problema trivial.

---

## 1. `verificar.py`: o verificador determinístico

**O que faz:** recebe um arquivo `.lean` e o nome do teorema e responde 3 perguntas, sem nenhuma IA:

| Pergunta | Como descobre |
|---|---|
| Compilou? | Roda `lake env lean arquivo.lean` (o compilador do Lean com o mathlib) e procura `error` na saída |
| Quantos `sorry`? | Conta as mensagens `declaration uses 'sorry'` (`sorry` é o "pulei essa parte" do Lean) |
| Usou algum axioma "trapaça"? | Acrescenta `#print axioms teorema` no fim de uma **cópia** do arquivo. O Lean lista todos os axiomas de que a prova depende |

**Por que os axiomas importam:** uma prova "completa" em Lean só pode depender de 3 axiomas padrão: `propext`, `Classical.choice` e `Quot.sound`. Qualquer outro é suspeito:
- `sorryAx` → tem `sorry` escondido em algum lema;
- um nome inventado (ex.: `atalho`) → alguém escreveu `axiom atalho : ...`, ou seja, *assumiu* o que devia provar.

**Passos do código:**
1. Copia o arquivo para um temporário e acrescenta `#print axioms` no fim (o original não é tocado).
2. Roda o Lean **uma vez** (carregar o mathlib custa ~45 s; antes rodava 2 vezes).
3. Lê a saída: erros, número de `sorry`, axiomas de cada teorema.
4. Procura `axiom`, `native_decide` e `admit` no texto, como alertas extras.
5. `verificado_sem_ressalvas` só é verdadeiro se compilou **e** tem 0 `sorry` **e** nenhum axioma fora dos 3 padrão.
6. Código de saída 0 = aprovado, 1 = reprovado (assim o orquestrador, ou um script, decide sem ler texto).

**O que ele NÃO faz:** dizer se o enunciado em Lean é o problema de verdade. Se alguém formalizar um enunciado mais fácil, ele aprova. É por isso que existe o juiz, e por isso a resposta final continua sendo humana.

**Como testei:** 3 arquivos de controle em `produto/harness/testes/`: `Limpo` (deve passar), `ComSorry` e `ComAxioma` (devem falhar). Foi assim que achei um bug: no Lean 4.37 a mensagem de `sorry` usa crase, e o código contava 0.

---

## 2. `orquestrador.py`: o gerente

### Cada agente é um processo
A função `agente(papel, tarefa, ferramentas, max_turnos)` roda:

```
claude -p --output-format json
       --append-system-prompt-file papeis/<papel>.md   ← quem ele é
       --allowedTools <só as ferramentas desse papel>  ← o que pode fazer
       --disallowedTools WebSearch WebFetch            ← (calibração) sem web
       --max-turns N  --max-budget-usd X               ← limites
```

A tarefa vai pela entrada padrão. A resposta vem em JSON, com o texto, o custo, o número de turnos e as permissões negadas. Tudo é gravado em `registro/execucoes/<id>/` (prompt, resposta, `estado.json`, `log.md`).

**Por que o prompt do papel vai em arquivo:** no Windows o `claude` é um `.cmd`, e um argumento com quebra de linha cortava o comando. As flags de permissão seguintes sumiam e nenhum agente conseguia gravar arquivos (bug achado no teste).

### Os 5 papéis

| Papel | Ferramentas | Saída esperada |
|---|---|---|
| literatura | WebSearch, WebFetch | já foi resolvido? fontes (pulado na calibração) |
| propositor | ler/escrever arquivos, Python | `informal.md` + `ALEGAÇÃO: prova completa / com lacunas / não resolvi` |
| crítico | ler, Python | JSON `{"defeito_fatal": true/false, ...}` |
| formalizador | ler/escrever, busca no mathlib, **rodar `verificar.py`** | arquivo `.lean` + `STATUS: ...` |
| juiz | só ler | JSON `{"fiel": true/false, "diferencas": [...]}` |

Cada papel recebe **só** o que precisa. O juiz não pode editar nada; o formalizador não pode rodar `lake build` (proibido depois do travamento de 14 min).

### O fluxo (função `rodar`)

```
1. literatura            (pulada na calibração)
2. repete até 3 vezes:
       propositor escreve informal.md
       crítico procura defeito fatal
       se não achou → sai do laço; se achou → a crítica volta ao propositor
3. repete até 4 vezes:
       formalizador escreve P728.lean
       verificar.py (código, sem IA) julga
       se aprovado → sai; senão → o relatório do verificador volta ao formalizador
                                   ("corrija, sem enfraquecer o enunciado")
4. juiz compara o enunciado original com o enunciado em Lean
5. relatorio.md montado pelo código (não por um agente)
```

**Onde está cada padrão do estado da arte:**
1. *Verificador como fonte da verdade:* o passo 3 só termina pelo `verificar.py`, nunca pelo que o agente diz.
2. *Papéis separados:* 5 prompts, 5 conjuntos de ferramentas.
3. *Estado fora do modelo:* cada chamada começa do zero; o que liga uma à outra são arquivos (`informal.md`, `.lean`, relatórios).
4. *Coordenação em código:* quantas rodadas, quando parar e o orçamento são decididos pelo Python.

### Limites de segurança
- `--orcamento` (US$ 40 por execução, padrão): antes de cada chamada, o código confere o gasto acumulado.
- `--timeout-min`: uma chamada travada vira "erro: timeout" registrado, e a execução segue.
- Na calibração a web é bloqueada **por flag**, não por um pedido no prompt (um pedido o agente poderia ignorar).

### Bug conhecido (achado no #728)
O laço do passo 2 considerava "aceito" quando o crítico não achava defeito fatal. Mas na 2ª rodada o crítico não achou defeito *porque o argumento admitia honestamente a lacuna*. O relatório marcou como "aceito pelo crítico" um argumento que o próprio autor dizia estar incompleto. A correção: só aceitar se, **além disso**, o propositor alegar `prova completa`.

---

## Perguntas prováveis do professor (e respostas curtas)

- **Por que não deixar um agente só fazer tudo?** Testei: ele se perde (20 min num problema trivial, editou arquivo errado). Separado e com limites em código, resolveu em 2 turnos.
- **O Lean compilar quer dizer que está provado?** Quer dizer que a prova prova *o enunciado em Lean*. Se esse enunciado é o problema de Erdős, quem decide é a leitura humana. O juiz-LLM ajuda, mas não é prova.
- **Por que `#print axioms`?** Porque `sorry` e `axiom` deixam o arquivo compilar sem provar nada; os axiomas denunciam isso.
- **Como você impediu o agente de copiar a solução?** Bloqueei a web por flag. Mas o modelo pode ter visto a solução no treino (ela é de jan/2026), e isso eu não consigo bloquear: é um limite declarado no artigo.
