# Setup Ollama (Free, Local LLM)

Ollama te permite usar modelos de IA locales **sin API keys**, **sin costos** y **sin internet después de descargarlo**.

## Instalación (5 minutos)

### Linux / Mac
```bash
# Descargar e instalar Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Iniciar el servidor (en otra terminal)
ollama serve
```

### Windows
1. Descargar desde: https://ollama.ai/download
2. Instalar normalmente
3. Se inicia automáticamente en background

## Descargar un modelo

En otra terminal/ventana:

```bash
# Llama 2 (7B - recomendado, ~4GB)
ollama pull llama2

# O Mistral (más rápido, ~5GB)
ollama pull mistral

# O Neural Chat (bueno para español, ~5GB)
ollama pull neural-chat
```

Espera a que termine (5-15 min según conexión).

## Verificar que funciona

```bash
# Probar el servidor
curl http://localhost:11434/api/generate -d '{
  "model": "llama2",
  "prompt": "¿Cuál es la capital de España?",
  "stream": false
}'
```

Deberías ver una respuesta JSON con la respuesta.

## Usar con ScrapeGraphAI

### Scripts para Ollama:
```bash
cd /home/user/RC/Scrapegraph-ai

# Opción 1: Búsqueda simple
uv run python examples/search_frontera_ollama.py

# Opción 2: Extracción estructurada
uv run python examples/scrape_frontera_ollama.py
```

### En tus propios scripts:

```python
from scrapegraphai.graphs import SmartScraper

config = {
    "llm": {
        "model": "ollama/llama2",  # o mistral, neural-chat
        "api_base": "http://localhost:11434",
    }
}

scraper = SmartScraper(
    prompt="Tu pregunta aquí",
    source="https://ejemplo.com",
    config=config
)

result = scraper.run()
```

## Troubleshooting

### Error: "Connection refused localhost:11434"
- Asegúrate que Ollama está running: `ollama serve`
- Verifica que está en http://localhost:11434

### Error: "model not found"
- Descarga el modelo primero: `ollama pull llama2`

### Muy lento
- Llama2 es más lento, prueba Mistral: `ollama pull mistral`
- Si solo tienes CPU (sin GPU), es normal que sea lento

### Modelo se congela
- Aumenta timeout en config:
```python
config = {
    "llm": {
        "model": "ollama/llama2",
        "api_base": "http://localhost:11434",
        "timeout": 120,  # segundos
    }
}
```

## Modelos disponibles

```bash
ollama pull llama2          # General purpose
ollama pull mistral         # Muy rápido
ollama pull neural-chat     # Bueno para español
ollama pull openchat        # Rápido y bueno
ollama pull dolphin-mixtral # Potente
```

Ver todos: https://ollama.ai/library

## Recomendación

Para "comunicados de frontera" (búsqueda en español):
```bash
ollama pull mistral
# Luego edita los scripts y cambia:
# "model": "ollama/mistral"
```

Mistral es:
- Rápido
- Bueno en español
- Consume menos recursos
- Ideal para scraping
