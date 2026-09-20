# Border Commands (Comandos de Frontera) Web Scraping

Scripts para extraer y analizar menciones de comandos de frontera de la web usando ScrapeGraphAI.

## Archivos

### 1. `search_frontera.py`
Script simple que busca en Google y extrae todas las menciones sobre "comandos de frontera".

**Uso:**
```bash
# Copiar el archivo de configuración
cp .env.example.frontera .env

# Editar .env y agregar tu OPENAI_API_KEY
nano .env

# Ejecutar
python search_frontera.py
```

**Output:**
- Lista de URLs encontradas
- Resumen de menciones
- Información de fuentes

### 2. `scrape_frontera_schema.py`
Script avanzado que extrae datos estructurados con esquema Pydantic.

Extrae para cada reporte:
- Título
- Fuente/Publicación
- Fecha
- Resumen
- Ubicación de frontera
- Puntos clave

**Uso:**
```bash
python scrape_frontera_schema.py
```

**Output:**
- JSON estructurado con todos los reportes
- Número total de reportes encontrados
- Información detallada por reporte

## Requisitos

### API Key de OpenAI
1. Crear cuenta en https://platform.openai.com
2. Generar API key en https://platform.openai.com/api-keys
3. Agregar a `.env`:
   ```
   OPENAI_API_KEY=sk-...
   ```

### Modelos alternativos

Si no tienes OpenAI, puedes usar:

**Ollama (local):**
```bash
# Instalar Ollama: https://ollama.ai

# Descargar modelo
ollama pull llama2

# Ejecutar servidor
ollama serve
```

Luego editar los scripts para usar:
```python
graph_config = {
    "llm": {
        "model": "ollama/llama2",
        "api_base": "http://localhost:11434",
    }
}
```

**Otros proveedores soportados:**
- Mistral AI
- Groq
- DeepSeek
- Claude (vía LangChain)

## Personalización

### Cambiar el objetivo de búsqueda

En `search_frontera.py`, editar:
```python
prompt="Buscar menciones de [tu tema aquí]"
```

### Agregar más fuentes

En `scrape_frontera_schema.py`, agregar URLs:
```python
sources = [
    "https://sitio1.com",
    "https://sitio2.com",
    "https://sitio3.com",
]
```

### Modificar el esquema de datos

Editar la clase `BorderReport` para extraer otros campos:
```python
class BorderReport(BaseModel):
    field_name: str = Field(description="Descripción del campo")
    # ... más campos
```

## Troubleshooting

### "Invalid API key"
- Verificar que OPENAI_API_KEY está en .env
- Verificar que la clave es válida en platform.openai.com

### "Connection timeout"
- Verificar conexión a internet
- Intentar con proxy si está restringida la salida

### "No results found"
- Cambiar el prompt con búsqueda más específica
- Intentar con diferentes URLs

## Notas

- Los scripts respetan `robots.txt`
- Se recomienda agregar delays entre requests
- Para uso en producción, considerar rate limiting
