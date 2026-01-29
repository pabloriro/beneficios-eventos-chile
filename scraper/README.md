# Scraper - Beneficiate

Scraper de beneficios bancarios chilenos y eventos culturales.

## Tecnologías

- Python 3.11
- requests
- BeautifulSoup4 (`html.parser` - compatible con macOS Catalina)
- lxml (opcional)

## Configuración

```bash
# Crear entorno virtual de Python 3.11
python3.11 -m venv venv
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

## Uso

### Scraper de Beneficios Bancarios

```bash
# Activar entorno virtual
source venv/bin/activate

# Ejecutar scraper principal (bancos + cultura)
python scraper.py

# Ejecutar solo scraper de cultura
python cultura.py

# Scraper de prueba (visual)
python test_scraper.py
```

## Archivos

### `scraper.py`
Scraper principal que extrae beneficios de:
- Banco de Chile
- Santander
- BCI
- Banco Estado

Genera `web/public/beneficios.json`

### `cultura.py`
Scraper de eventos culturales que extrae de:
- ChileCultura (oficial)
- MNBA (Museo Nacional de Bellas Artes)
- GAM (Centro Cultural)
- Teatro Municipal
- Keai

Genera `web/public/cultura.json`

### `test_scraper.py`
Script de prueba para verificación visual del scraping.

## Estructura del JSON

### beneficios.json
```json
{
  "fecha_actualizacion": "2026-01-29T...",
  "total": 12,
  "beneficios": [
    {
      "id": "bc-1",
      "banco": "Banco de Chile",
      "titulo": "Descuentos en entretenimiento",
      "descripcion": "...",
      "categoria": "Entretenimiento",
      "url": "https://...",
      "fecha_extraccion": "2026-01-29T..."
    }
  ]
}
```

### cultura.json
```json
{
  "fecha_actualizacion": "2026-01-29T...",
  "total": 21,
  "eventos": [
    {
      "id": "cultura-0",
      "titulo": "Festival de Jazz en Providencia",
      "fecha": "2026-01-30",
      "hora": "19:00",
      "ubicacion": {
        "region": "Metropolitana",
        "comuna": "Providencia",
        "lugar": "Teatro Nescafé"
      },
      "tipo": "Música",
      "descripcion": "...",
      "url": "https://...",
      "imagen": "https://..."
    }
  ]
}
```

## Fuentes

### Beneficios Bancarios
- Banco de Chile: https://www.bancochile.cl/cgi-bin/cgi_PFDIR?servicios=personas_beneficios
- Santander: https://www.santander.cl/beneficios
- BCI: https://www.bci.cl/beneficios
- Banco Estado: https://www.bancoestado.cl/beneficios

### Eventos Culturales
- ChileCultura: https://chilecultura.gob.cl/events/search/
- MNBA: https://www.mnba.gob.cl/cartelera/proximos
- GAM: https://gam.cl/programacion/
- Teatro Municipal: https://municipal.cl/espectaculos/
- Keai: https://keai.cl/

## Troubleshooting

### Error "Couldn't find a tree builder with the features you requested: lxml"

El script usa `html.parser` que viene incluido con Python. Si ves este error, verifica que no haya referencias a `lxml` en el código.

### Error "Python 3.11 not found"

```bash
# Instalar Python 3.11
brew install python@3.11

# O descargar desde
# https://www.python.org/downloads/
```

### El scraper no genera archivos JSON

1. Verifica que tengas permisos de escritura
2. Ejecuta con verbose para ver errores
3. Verifica que la carpeta `web/public/` existe

## Notas para macOS Catalina

- Usa `html.parser` en lugar de `lxml` para máxima compatibilidad
- No requiere navegadores como Playwright o Selenium
- Compatible con versiones antiguas de macOS

## Development

### Agregar nuevo banco

1. Crear función `scrape_nuevo_banco()` en `scraper.py`
2. Agregar a la lista `bancos_funcs`
3. Agregar colores en `web/app/page.tsx`

### Agregar nueva fuente cultural

1. Crear función `scrape_nueva_fuente()` en `cultura.py`
2. Agregar llamada en `scrape_cultura()`
3. Implementar lógica de extracción con BeautifulSoup
