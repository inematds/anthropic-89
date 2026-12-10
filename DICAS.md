# O que a Anthropic pede para você revisar

O *harness* é o que cerca o modelo: instruções, ferramentas, permissões, validações e limites.
Em 8 de dezembro de 2026, a equipe do Claude Code publicou exemplos de regras antigas que podem
custar mais ou piorar o resultado em modelos novos. A coluna do meio dá uma hipótese para o seu teste.

| Regra que merece investigação | Mudança para testar | O que conferir |
|---|---|---|
| Um segundo modelo julga toda chamada | Mantenha as travas por ação. Mova a revisão qualitativa de rotina para a entrega ou para um marco de risco. | Aceite final, falhas por tipo e gasto total dos dois modelos. |
| Consultar outra vez por padrão | Aproveite a evidência já coletada. Repita quando houver mudança de estado, divergência ou exigência de validação. | Resultado confirmado e consultas repetidas. |
| Mandar o agente escrever um roteiro de raciocínio | Peça decisão, evidência observável e ponto em aberto. | Rastreabilidade e quantidade de texto para chegar à decisão. |
| Forçar o mesmo roteiro em todo pedido | Dê objetivo, motivo e teste de aceite. Fixe a ordem onde houver dependência ou risco. | Entregas que passam e violações de sequência. |
| Criar ferramentas com funções sobrepostas | Use uma interface simples para operações equivalentes. Preserve a ferramenta estreita que impõe permissão ou tem ganho medido. | Erros de seleção, efeitos externos e chamadas. |
| Delegar toda pesquisa | Compare um só agente com delegação seletiva quando houver contexto independente ou paralelismo útil. | Se a busca foi refeita, tempo e esforço dos agentes. |
| Reaproveitar o teto de um modelo antigo | Calibre com tarefas reais, mostre o orçamento e registre cortes. | Tarefas terminadas, qualidade e consumo por aprovação. |
| Usar um prazo que o agente não enxerga | Mostre o tempo restante e o estado que precisa ser salvo para retomar. | Prazos, interrupções e retomadas. |
| Acrescentar “seja extremamente cuidadoso” | Nomeie a condição que exige cuidado e, quando disponível, compare níveis de esforço. | Erros que importam e custo das checagens extras. |

[A publicação da Anthropic e os gráficos do estudo](https://claude.dev/blog/unhobbling-agent-harnesses/)

## Onde entram os 89%

Na Figura 3, a base custou **1,81 centavo de dólar por tíquete** e a variante revisada a cada
chamada custou **3,42 centavos**, com a mesma acurácia observada. A diferença é **+89% sobre a
base**. Voltar de 3,42 para 1,81 é cerca de **47% a menos sobre o custo maior**. Ambos os
percentuais descrevem o mesmo intervalo a partir de bases diferentes. A unidade é custo por
tíquete no experimento. Tokens e cota de assinatura são métricas distintas.

A consulta repetida (+23%), a delegação obrigatória (+55%) e o reforço genérico de cuidado (+11%)
foram variantes com linhas de base próprias. No teste de orçamento, 37 de 90 tíquetes do fim do
turno foram resolvidos com o aviso de 6 mil tokens. Com 40 mil, foram 90 de 90. Nenhum desses
números serve como orçamento recomendado para outro fluxo. Na avaliação com oito problemas inseridos separadamente, a auditoria reduziu o custo médio de 2,23¢ a 1,72¢ por tíquete (cerca de 23%), e a acurácia foi de 99,1% a 99,9%. [Figura 10 do artigo](https://claude.dev/blog/unhobbling-agent-harnesses/).

## Pedido para copiar

> Audite este projeto em modo somente leitura. Encontre regras que forçam revisão a cada chamada, consultas repetidas, passos rígidos, ferramentas redundantes, delegação obrigatória ou limites mal calibrados. Para cada suspeita, cite arquivo e linha, diga o que a regra protege, proponha uma mudança reversível e defina como medir qualidade e consumo no mesmo trabalho. Preserve permissões, confirmações e testes de aceite. Separe evidência de hipótese. Entregue o relatório sem editar arquivos.

## Um exemplo que dá para testar

**A:** toda consulta passa pelo segundo modelo, mesmo sem efeito externo.
**B:** a autorização continua no ponto da ação. A revisão qualitativa de rotina recebe a entrega
e os casos de exceção. O mesmo teste de aceite roda em A e B. Guarde o total de chamadas e de todas
as tentativas, incluindo falhas. Promova B só se passar nos critérios combinados.
