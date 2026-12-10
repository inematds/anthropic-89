# Anthropic 89

[![Anthropic 89 · Auditoria de agentes](guia/assets/banner.jpg)](https://inematds.github.io/anthropic-89/guia/)

[Guia em português](https://inematds.github.io/anthropic-89/guia/) · [English](README.en.md) · [Español](README.es.md) · [Playbook](PLAYBOOK.md)

## O que é

Um kit independente do INEMA para encontrar regras que fazem agentes trabalhar em dobro. Parte de um experimento da Anthropic: obrigar um segundo modelo a conferir cada chamada elevou o custo por tíquete em 89%, com a mesma acurácia observada. O kit ensina a investigar a própria configuração, preservar controles e testar uma mudança por vez.

- [Dicas, fontes e pedido de auditoria](DICAS.md)
- [Auditoria de leitura do ambiente INEMA](AUDITORIA.md)
- [Planilha em branco](kit/comparacao.csv) e [exemplo sintético](exemplos/comparacao.csv)
- [Artigo da Anthropic de 8 de dezembro de 2026](https://claude.dev/blog/unhobbling-agent-harnesses/)

## Instalação técnica

Use Python 3.9 ou posterior. Na pasta do repositório, use estes comandos para conferir o kit:

```bash
python3 kit/auditar.py exemplos/CLAUDE.md
python3 kit/comparar.py exemplos/comparacao.csv
```

O primeiro lista tamanhos, hashes e linhas candidatas. O segundo confere os pares A/B e calcula a variação de consumo por entrega aprovada. Os dados do exemplo são sintéticos. Para auditar o seu ambiente, passe apenas arquivos de instruções que você escolheu. A execução funciona localmente com a biblioteca padrão. O inventário divulga caminhos dos arquivos na saída, então resuma os resultados antes de compartilhar.

## O processo, do início ao fim

1. 🧠 Escolha uma tarefa conferível e escreva o critério de aceite.
2. ⚙️ Rode `python3 kit/auditar.py arquivo.md` e confira as linhas marcadas. Use o pedido de DICAS.md para investigar hipóteses.
3. 🧠 Se a sua versão oferecer o diagnóstico, use `/doctor prompt-audit caminho/do/projeto` para auditar instruções. Se você mantém um agente na Claude Platform, consulte `/claude-api prompt-audit` e `/claude-api harness-audit` para rever os prompts e a implementação. Trabalhe em modo de leitura até decidir o que testar. [Instruções da Anthropic](https://claude.dev/blog/unhobbling-agent-harnesses/#applying-this-guidance).
4. 🧠 Faça a versão B em uma cópia. Rode as mesmas entradas com o mesmo modelo e condições, alternando a ordem A/B. Registre também as falhas.
5. ⚙️ Preencha `kit/comparacao.csv` e rode `python3 kit/comparar.py kit/comparacao.csv`. Compare a métrica observada, tempo, chamadas e aprovação.

🎬 Vídeo demonstrativo em produção para o lives4.
