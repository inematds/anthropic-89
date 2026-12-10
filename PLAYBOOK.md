# Monte e compare duas regras em uma pasta vazia

Você vai montar um experimento local de auditoria. O fluxo é **inventário → hipótese → A/B → veredito**.

## Antes de começar

Você precisa de Python 3.9 ou posterior, uma tarefa de baixo risco que dê para conferir
e uma métrica que o seu ambiente mostre. Os scripts usam a biblioteca padrão e rodam
sem cobrança de serviço. A execução A/B no seu agente segue o plano que você já usa.

## O processo

1. **🧠 Prepare a bancada.** Baixe ou clone o repositório Anthropic 89. Na raiz da cópia, monte uma pasta vazia e instale as peças.

   ```bash
   bancada=$(mktemp -d)
   cp kit/auditar.py kit/comparar.py exemplos/CLAUDE.md "$bancada/"
   cp exemplos/comparacao.csv "$bancada/ensaio.csv"
   head -n 1 "$bancada/ensaio.csv" > "$bancada/comparacao.csv"
   cd "$bancada"
   ls
   ```

   A lista contém `auditar.py`, `comparar.py`, `comparacao.csv`, `CLAUDE.md` e `ensaio.csv`.
   O primeiro programa faz inventário, o segundo resume as rodadas, o CSV vazio registra o seu
   teste, a instrução simula regras antigas e o ensaio é uma comparação sintética conhecida.

2. **⚙️ Colete as pistas.**

   ```bash
   python3 auditar.py CLAUDE.md > inventario.json
   python3 -m json.tool inventario.json
   ```

   Confira cinco linhas, campos de tamanho e hash e uma pista de revisão na terceira linha.

3. **🤖 Proponha uma única mudança.** Abra a sua pasta de teste no agente e cole o [pedido em DICAS.md](DICAS.md).
   Copie a regra atual para A e escreva B em uma cópia. Preserve permissões e testes. Registre a hipótese e o teste
   de aceite antes da execução.

4. **🧠 Colete as rodadas e ⚙️ calcule o total.** Use entradas equivalentes, a mesma versão de modelo, o mesmo
   esforço, ferramentas, critérios e condição de cache comparável. Alterne a ordem A/B e repita. Cada linha representa
   uma tentativa completa, inclusive trabalho que falhou. Use `passou=1` para aprovado e `0` para reprovado.
   Use uma unidade em todo o CSV: `tokens`, `usd` ou `pp_cota` (pontos percentuais observados da mesma janela de cota).
   Use vírgula para separar campos e ponto para casas decimais.

   ```bash
   python3 comparar.py ensaio.csv
   ```

   O ensaio deve imprimir duas aprovações em cada versão e **−22,73%** por entrega aprovada.
   Aplique o mesmo comando a `comparacao.csv` quando concluir suas rodadas.

## Operação e recuperação

Rode de novo depois de trocar modelo, ferramentas ou regras importantes. Guarde a entrada, o critério
e o relatório com data. Se o comparador apontar par ausente, inclua A e B com o mesmo caso e rodada.
Se uma variante reprovar mais, investigue as falhas antes de incorporar a regra. Para voltar, use a cópia de A.
