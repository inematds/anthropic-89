# Auditoria de leitura do ambiente INEMA

O kit inventariou cinco arquivos de instruções e memória acessíveis à sessão. Esta tabela divulga volumes e funções.

| Entrada | Bytes | Linhas |
|---|---:|---:|
| Regras globais na fonte Claude Code | 19.762 | 123 |
| Cópia global usada pelo Codex | 21.562 | 136 |
| Entrada Codex no WiFi | 1.086 | 10 |
| Regras do WiFi | 10.628 | 115 |
| Índice de memória WiFi | 18.836 | 176 |
| **Total em disco** | **71.874** | **560** |

## O que apareceu nesta sessão

1. **Uma política circula em duas versões.** A revisão independente aparece na fonte global e na cópia do Codex. A sessão recebeu a cópia e também abriu a fonte e a memória por instrução explícita. A duplicação configura uma hipótese de custo recorrente. Um teste com tarefa interna de baixo risco pode comparar as duas leituras com uma entrada portátil que carregue regras especializadas sob demanda, preservando precedência e segurança.
2. **Revisor do resultado e revisor de cada chamada têm funções diferentes.** A regra encontrada pede um parecer independente sobre o resultado do fluxo. O estudo mediu um modelo extra antes de cada chamada de ferramenta. A hipótese local é testar a frequência da revisão em entregas internas de baixo risco. Publicação, permissões e verificações obrigatórias ficam no protocolo.
3. **Caixa alta e prazos precisam de leitura humana.** O inventário sinalizou seis linhas de ênfase e uma de tempo em cada arquivo global. Uma linha pode proteger autorização ou limite real. Para prazos, observe uma execução e confronte o que a interface mostra com o limite configurado.

A sessão também recebeu saídas de descoberta truncadas quando várias leituras grandes foram reunidas. Para reproduzir a investigação com menor entrada visível, selecione seções por tema, guarde arquivos completos localmente e devolva ao contexto apenas contagens, erros e trechos necessários.

## Limites da medição

São tamanhos em disco e observações de leitura. Consumo da sessão, economia de assinatura e efeito de uma configuração candidata exigem um A/B. O inventário só lê arquivos. A auditoria de referência de **Prompt sem Desperdício** também registrou uma execução anterior do comando de diagnóstico do Claude Code.

[Projeto de referência e auditoria anterior](https://inematds.github.io/prompt-sem-desperdicio/guia/)
