# Anthropic 89

[![Anthropic 89 · Auditoría de agentes](guia/assets/banner-es.jpg)](https://inematds.github.io/anthropic-89/guia/es/)

[Guía en español](https://inematds.github.io/anthropic-89/guia/es/) · [Português](README.md) · [English](README.en.md) · [Español](README.es.md) · [Manual de implementación (en portugués)](PLAYBOOK.md)

## Qué es

Un kit independiente de INEMA para detectar reglas que hacen que los agentes trabajen el doble. Parte de un experimento de Anthropic en el que exigir que un segundo modelo verificara cada llamada elevó el costo por ticket un 89 %, con la misma precisión observada. El kit enseña a investigar tu propia configuración, conservar los controles y probar un cambio a la vez.

- [Consejos, fuentes y solicitud de auditoría (en portugués)](DICAS.md)
- [Auditoría de lectura del entorno INEMA (en portugués)](AUDITORIA.md)
- [Hoja de cálculo en blanco](kit/comparacao.csv) y [ejemplo sintético](exemplos/comparacao.csv)
- [Artículo de Anthropic del 8 de diciembre de 2026 (en inglés)](https://claude.dev/blog/unhobbling-agent-harnesses/)

## Instalación técnica

Usa Python 3.9 o posterior. Desde la carpeta del repositorio, ejecuta estos comandos para comprobar el kit:

```bash
python3 kit/auditar.py exemplos/CLAUDE.md
python3 kit/comparar.py exemplos/comparacao.csv
```

El primero enumera tamaños, hashes y líneas que conviene revisar. El segundo verifica los pares A/B y calcula la variación del consumo por entrega aprobada. Los datos del ejemplo son sintéticos. Para auditar tu entorno, pasa únicamente los archivos de instrucciones que hayas elegido. El kit se ejecuta de forma local con la biblioteca estándar. El inventario muestra las rutas de los archivos en la salida, así que resume los resultados antes de compartirlos.

## El proceso de principio a fin

1. 🧠 Elige una tarea cuyo resultado puedas verificar y escribe el criterio de aceptación.
2. ⚙️ Ejecuta `python3 kit/auditar.py arquivo.md` y revisa las líneas marcadas. Usa la solicitud de auditoría de `DICAS.md` para investigar tus hipótesis.
3. 🧠 Si el diagnóstico está disponible en tu versión de Claude Code, usa `/doctor prompt-audit caminho/do/projeto` para auditar las instrucciones. Si mantienes un agente en Claude Platform, consulta `/claude-api prompt-audit` y `/claude-api harness-audit` para revisar los prompts y la implementación. Trabaja en modo de solo lectura hasta decidir qué probar.
4. 🧠 Prepara la versión B en una copia. Ejecuta ambas versiones con las mismas entradas, el mismo modelo y las mismas condiciones, alternando el orden A/B. Registra también los fallos.
5. ⚙️ Completa `kit/comparacao.csv` y ejecuta `python3 kit/comparar.py kit/comparacao.csv`. Compara el consumo por entrega aprobada, el tiempo, las llamadas y la aprobación de las entregas.

🎬 Vídeo de demostración en producción para el canal lives4.