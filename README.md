# Beneficiate - Beneficios Bancarios y Eventos Culturales de Chile

Una aplicación web que muestra beneficios bancarios chilenos y eventos culturales filtrados por región y comuna.

## Estructura del Proyecto

```
beneficiate/
├── scraper/                    # Python 3.11 + BeautifulSoup
│   ├── scraper.py              # Scraper principal de bancos
│   ├── cultura.py              # Scraper de eventos culturales
│   ├── test_scraper.py         # Scraper de prueba (visual)
│   ├── requirements.txt
│   └── README.md
├── web/                        # Next.js + TypeScript + Tailwind
│   ├── app/
│   │   ├── page.tsx            # Página de inicio (beneficios)
│   │   ├── cultura/
│   │   │   └── page.tsx        # Página de eventos culturales
│   │   └── layout.tsx          # Layout principal
│   ├── public/
│   │   ├── beneficios.json     # Generado por scraper.py
│   │   └── cultura.json        # Generado por cultura.py
│   ├── package.json
│   └── README.md
├── iniciar_todo.command        # ⭐ UN SOLO COMANDO PARA TODO
├── probar_scraper.command      # Solo scraper (opcional)
├── iniciar_web.command         # Solo web (opcional)
├── README.md                   # Este archivo
└── CLAUDE.md                   # Documentación para desarrolladores
```

---

## ⚡ INICIO RÁPIDO - Un solo comando

### 🖥️ Método 1: Doble clic (Más fácil)

Haz **doble clic** en `iniciar_todo.command`

Este script:
1. ✅ Configura el entorno Python (primera vez)
2. ✅ Instala dependencias Python y npm
3. ✅ Ejecuta el scraper de bancos
4. ✅ Ejecuta el scraper de eventos culturales
5. ✅ Genera `web/public/beneficios.json`
6. ✅ Genera `web/public/cultura.json`
7. ✅ Inicia la web en http://localhost:3000

⚠️ **Nota:** Si macOS muestra un aviso de seguridad:
- Ve a "Preferencias del Sistema > Seguridad y Privacidad"
- Haz clic en "Abrir de todas formas"

### 📝 Método 2: Terminal

```bash
cd "/Users/pabloriquelme/Desktop/respaldo offline/programacion/beneficiate"
./iniciar_todo.command
```

---

## 🎯 Características

### Beneficios Bancarios
- **Bancos incluidos**: Banco de Chile, Santander, BCI, Banco Estado
- **Categorías**: Entretenimiento, Viajes, Gastronomía, Retail, Salud, Educación, Transporte
- **Filtrado por banco**
- **Actualización automática** de datos

### Eventos Culturales
- **16 regiones de Chile** con todas sus comunas
- **Fuentes**: ChileCultura, MNBA, GAM, Teatro Municipal, Keai
- **Tipos de eventos**: Exposiciones, Música, Teatro, Cine, Talleres, Visitas
- **Filtros**:
  - Por región y comuna
  - Por tipo de evento
  - Por fecha (hoy, esta semana, este mes)
- **Eventos futuros** (próximos 30 días)
- **Enlaces directos** a páginas de detalles de eventos

---

## 🔄 Flujo de Datos

```
┌─────────────────┐
│  scraper.py     │
│  (Bancos)       │
└────────┬────────┘
         │
         ├──┐
         │  │
         ▼  ▼
┌──────────────────────────────────┐
│  web/public/beneficios.json      │  ← Datos de bancos
└────────┬─────────────────────────┘
         │
┌─────────────────┐
│  cultura.py     │
│  (Eventos)      │
└────────┬────────┘
         │
         ▼
┌──────────────────────────────────┐
│  web/public/cultura.json         │  ← Datos culturales
└────────┬─────────────────────────┘
         │
         ▼
┌──────────────────────────────────┐
│  Next.js App                     │
│  - / (Beneficios Bancarios)      │
│  - /cultura (Eventos Culturales) │
│  http://localhost:3000           │
└──────────────────────────────────┘
```

---

## 📋 Comandos Individuales (Opcionales)

Si prefieres ejecutar scraper y web por separado:

### Solo Scraper de Bancos:
```bash
cd scraper
source venv/bin/activate
python scraper.py      # Genera beneficios.json
```

### Solo Scraper Cultural:
```bash
cd scraper
source venv/bin/activate
python cultura.py      # Genera cultura.json
```

### Solo Web:
```bash
cd web
npm run dev
# Abrir http://localhost:3000
```

---

## 🛠️ Troubleshooting

### El scraper tarda mucho la primera vez
- Es normal, está descargando dependencias
- La próxima vez será instantáneo

### La web no muestra datos
- Verifica que los archivos JSON existen:
  - `web/public/beneficios.json`
  - `web/public/cultura.json`
- Ejecuta primero los scrapers

### Error "Python 3.11 not found"
```bash
brew install python@3.11
# o descarga desde https://www.python.org/downloads/
```

### Las imágenes de eventos culturales no cargan
- Las imágenes se generan desde picsum.photos
- Verifica tu conexión a internet

---

## 📂 Archivos Generados

### web/public/beneficios.json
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

### web/public/cultura.json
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

---

## 🚀 Tecnologías

### Scraper (Python)
- Python 3.11
- requests
- BeautifulSoup4 (`html.parser` - compatible con macOS Catalina)
- lxml (opcional)

### Web (Next.js)
- Next.js 14
- React 18
- TypeScript
- Tailwind CSS 4

---

## 📝 Próximos Pasos

1. ✅ **Probar el MVP** - Ejecutar `iniciar_todo.command`
2. 🔍 **Inspeccionar datos** - Revisar archivos JSON generados
3. 🏦 **Agregar más bancos** - Scrapear más instituciones
4. 🎭 **Mejorar scraper cultural** - Integrar más fuentes
5. 🎨 **Mejorar el UI** - Agregar más filtros, búsqueda avanzada
6. 📱 **Desplegar** - Vercel, Netlify, etc.

---

## 🔧 Notas para macOS Catalina

- BeautifulSoup con `html.parser` funciona perfectamente
- No requiere dependencias de navegadores como Playwright
- Compatible con versiones antiguas de macOS

---

## 📄 Licencia

Este proyecto es un desarrollo personal para demostración de scraping y desarrollo web.
