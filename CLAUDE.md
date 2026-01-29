# CLAUDE.md - Documentación Técnica para Desarrolladores

Documentación técnica y de referencia para el proyecto Beneficiate.

## Tabla de Contenidos

- [Arquitectura](#arquitectura)
- [Estructura de Archivos](#estructura-de-archivos)
- [Scraper](#scraper)
- [Aplicación Web](#aplicación-web)
- [Flujo de Datos](#flujo-de-datos)
- [Desarrollo](#desarrollo)
- [Troubleshooting](#troubleshooting)

---

## Arquitectura

### Stack Tecnológico

```
┌─────────────────────────────────────────────────────────┐
│                    Frontend (Next.js)                    │
│  - React 18                                              │
│  - TypeScript                                            │
│  - Tailwind CSS 4                                        │
│  - App Router                                            │
└──────────────────────┬──────────────────────────────────┘
                       │ JSON API (Static)
┌──────────────────────┴──────────────────────────────────┐
│              Backend (Python Scrapers)                   │
│  - Python 3.11                                           │
│  - requests + BeautifulSoup4                             │
│  - html.parser (macOS Catalina compatible)              │
└─────────────────────────────────────────────────────────┘
```

### Características Técnicas

- **Sin backend runtime**: Los datos se generan estáticamente
- **Multi-fuente scraping**: Varias fuentes para redundancia
- **Compatible con macOS Catalina**: No requiere Selenium/Playwright
- **JSON como API**: Archivos estáticos en `public/`

---

## Estructura de Archivos

### Scraper (`/scraper`)

```
scraper/
├── scraper.py              # Scraper principal de bancos
│   ├── scrape_banco_chile()
│   ├── scrape_santander()
│   ├── scrape_bci()
│   ├── scrape_banco_estado()
│   ├── categorizar_beneficio()
│   ├── scrape_cultura()    # Orquesta scraper cultural
│   └── main()
├── cultura.py              # Scraper de eventos culturales
│   ├── scrape_chilecultura()
│   ├── scrape_museos()
│   ├── scrape_keai()
│   ├── get_eventos_demo()  # Fallback con datos demo
│   ├── get_imagen_por_tipo()
│   ├── detectar_region_comuna()
│   └── REGIONES_COMUNAS    # Diccionario hardcoded
├── test_scraper.py         # Scraper de prueba visual
├── requirements.txt        # Dependencias Python
├── venv/                   # Entorno virtual (gitignore)
└── README.md
```

### Web (`/web`)

```
web/
├── app/
│   ├── page.tsx            # Home (beneficios bancarios)
│   ├── layout.tsx          # Layout raíz
│   ├── globals.css         # Estilos globales
│   └── cultura/
│       ├── page.tsx        # Página de eventos culturales
│       └── layout.tsx      # Layout específico cultura
├── public/
│   ├── beneficios.json     # Generado por scraper.py
│   └── cultura.json        # Generado por cultura.py
├── package.json            # Dependencias npm
├── tsconfig.json           # Configuración TypeScript
├── tailwind.config.ts      # Configuración Tailwind
└── next.config.ts          # Configuración Next.js
```

---

## Scraper

### scraper.py (Bancos)

```python
def scrape_banco_chile() -> List[Dict]:
    """Extrae beneficios del Banco de Chile"""

def scrape_santander() -> List[Dict]:
    """Extrae beneficios de Santander"""

def scrape_bci() -> List[Dict]:
    """Extrae beneficios de BCI"""

def scrape_banco_estado() -> List[Dict]:
    """Extrae beneficios de Banco Estado"""

def categorizar_beneficio(texto: str) -> str:
    """Determina la categoría de un beneficio"""

def scrape_cultura() -> bool:
    """Importa y ejecuta scraper de cultura"""

def main():
    """Función principal que ejecuta todos los scrapers"""
```

### cultura.py (Eventos Culturales)

```python
def scrape_chilecultura() -> List[Dict]:
    """Extrae eventos de ChileCultura (oficial)"""

def scrape_museos() -> List[Dict]:
    """Extrae eventos de MNBA, GAM, Teatro Municipal"""

def scrape_keai() -> List[Dict]:
    """Extrae eventos de Keai"""

def get_imagen_por_tipo(tipo: str, indice: int) -> str:
    """Retorna URL de imagen según tipo de evento"""

def detectar_region_comuna(texto: str) -> Tuple[str, str]:
    """Detecta región y comuna desde texto"""

def get_eventos_demo() -> List[Dict]:
    """Retorna eventos demo para todas las regiones"""

def scrape_cultura() -> int:
    """Función principal que scrapea todas las fuentes"""
```

### Estrategia de Scraping

1. **Intenta fuentes reales** (ChileCultura, Museos, etc.)
2. **Fallback a datos demo** si encuentra pocos eventos
3. **Filtra eventos futuros** (próximos 30 días)
4. **Limita a 100 eventos** para performance
5. **Clasificación geográfica** automática

---

## Aplicación Web

### Componentes React

#### `/app/page.tsx` (Home - Beneficios)

```typescript
type Beneficio = {
  id: string;
  banco: string;
  titulo: string;
  descripcion: string;
  categoria: string;
  url: string;
  fecha_extraccion: string;
};

// Estados:
const [data, setData] = useState<BeneficiosData | null>(null);
const [filtroBanco, setFiltroBanco] = useState<string | null>(null);
```

**Características:**
- Filtrado por banco
- Colores por banco
- Tarjetas con hover effects
- Responsive grid

#### `/app/cultura/page.tsx` (Eventos Culturales)

```typescript
type EventoCultural = {
  id: string;
  titulo: string;
  fecha: string;
  hora: string;
  ubicacion: {
    region: string;
    comuna: string;
    lugar: string;
  };
  tipo: string;
  descripcion: string;
  url: string;
  imagen: string;
};

// Estados:
const [selectedRegion, setSelectedRegion] = useState<string | null>(null);
const [selectedComuna, setSelectedComuna] = useState<string | null>(null);
const [filtroTipo, setFiltroTipo] = useState<string | null>(null);
const [filtroFecha, setFiltroFecha] = useState<string | null>(null);
```

**Características:**
- Selector de región (16 regiones)
- Selector de comuna dinámico
- Filtrado por tipo
- Filtrado por fecha (hoy, semana, mes)
- Tarjetas con imágenes
- Link a detalles del evento

### Estilos (Tailwind CSS)

```css
/* Colores por banco */
bg-blue-100 text-blue-800   /* Banco de Chile */
bg-red-100 text-red-800     /* Santander */
bg-yellow-100 text-yellow-800 /* BCI */
bg-green-100 text-green-800 /* Banco Estado */

/* Colores por tipo de evento */
bg-purple-100 text-purple-800 /* Exposición */
bg-pink-100 text-pink-800    /* Música */
bg-blue-100 text-blue-800    /* Teatro */
bg-orange-100 text-orange-800 /* Cine */
```

---

## Flujo de Datos

### 1. Ejecución de Scrapers

```
iniciar_todo.command
    ↓
python scraper.py
    ├── scrape_banco_chile()
    ├── scrape_santander()
    ├── scrape_bci()
    ├── scrape_banco_estado()
    └── scrape_cultura()
            └── python cultura.py
                ├── scrape_chilecultura()
                ├── scrape_museos()
                ├── scrape_keai()
                └── get_eventos_demo() (fallback)
    ↓
 Genera JSONs:
    ├── web/public/beneficios.json
    └── web/public/cultura.json
```

### 2. Carga de Datos en Web

```typescript
// Client-side fetch
async function getBeneficios(): Promise<BeneficiosData> {
  const response = await fetch("/beneficios.json");
  return await response.json();
}

async function getCultura(): Promise<CulturaData> {
  const response = await fetch("/cultura.json");
  return await response.json();
}
```

### 3. Filtrado

```typescript
// Por banco
const beneficiosFiltrados = filtroBanco
  ? data.beneficios.filter((b) => b.banco === filtroBanco)
  : data.beneficios;

// Por región y comuna
const eventosFiltrados = data.eventos.filter(evento => {
  if (selectedRegion && evento.ubicacion.region !== selectedRegion)
    return false;
  if (selectedComuna && evento.ubicacion.comuna !== selectedComuna)
    return false;
  // ... más filtros
  return true;
});
```

---

## Desarrollo

### Agregar Nuevo Banco

1. Crear función en `scraper/scraper.py`:

```python
def scrape_nuevo_banco():
    """Extrae beneficios del Nuevo Banco"""
    beneficios = []
    print("\n🏦 Nuevo Banco")

    url = "https://www.nuevobanco.cl/beneficios"

    try:
        response = requests.get(url, headers=get_headers(), timeout=30)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            # ... implementar lógica de extracción
            print(f"   ✅ {len(beneficios)} beneficios extraídos")
    except Exception as e:
        print(f"   ⚠️ Error: {e}")

    return beneficios
```

2. Agregar a lista de funciones:

```python
bancos_funcs = [
    scrape_banco_chile,
    scrape_santander,
    scrape_bci,
    scrape_banco_estado,
    scrape_nuevo_banco,  # ← Agregar aquí
]
```

3. Actualizar colores en `web/app/page.tsx`:

```typescript
const bancoColors: Record<string, string> = {
  "Nuevo Banco": "bg-purple-100 text-purple-800",
  // ...
};
```

### Agregar Nueva Fuente Cultural

1. Crear función en `scraper/cultura.py`:

```python
def scrape_nueva_fuente():
    """Extrae eventos de nueva fuente"""
    eventos = []
    print("\n🎪 Nueva Fuente")

    url = "https://www.nuevafuente.cl/eventos"

    try:
        response = requests.get(url, headers=get_headers(), timeout=30)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            # ... implementar lógica de extracción
            print(f"   ✅ {len(eventos)} eventos extraídos")
    except Exception as e:
        print(f"   ⚠️ Error: {e}")

    return eventos
```

2. Agregar a `scrape_cultura()`:

```python
# Si aún pocos, agregar nueva fuente
if len(todos_los_eventos) < 50:
    try:
        eventos = scrape_nueva_fuente()  # ← Agregar aquí
        todos_los_eventos.extend(eventos)
    except Exception as e:
        print(f"   ❌ Error Nueva Fuente: {e}")
```

---

## Troubleshooting

### Scraper

#### Error: "Couldn't find a tree builder with the features you requested: lxml"

**Solución:** Cambiar parser de `'lxml'` a `'html.parser'`:

```python
# Antes
soup = BeautifulSoup(response.text, 'lxml')

# Después
soup = BeautifulSoup(response.text, 'html.parser')
```

#### Error: "No se creó el archivo JSON"

**Posibles causas:**
1. Error en el scraper
2. Permisos de escritura
3. Ruta incorrecta

**Verificar:**

```bash
# Verificar ruta
ls -la web/public/

# Ejecutar scraper con verbose
python scraper.py
```

### Web

#### Error: "Failed to fetch JSON"

**Posibles causas:**
1. Archivo JSON no existe
2. Ruta incorrecta
3. Error de sintaxis en JSON

**Verificar:**

```bash
# Verificar que archivo existe
ls -la web/public/*.json

# Validar JSON
cat web/public/beneficios.json | python -m json.tool
cat web/public/cultura.json | python -m json.tool
```

#### Imágenes no cargan

**Verificar:**
1. Conexión a internet
2. URLs de imágenes son válidas
3. No hay bloqueo de referer

**Solución temporal:** Usar imágenes locales o placeholder service

---

## Referencias Rápidas

### Comandos Útiles

```bash
# Ejecutar scrapers
cd scraper && source venv/bin/activate && python scraper.py
cd scraper && source venv/bin/activate && python cultura.py

# Ejecutar web
cd web && npm run dev

# Validar JSON
python -m json.tool web/public/beneficios.json
python -m json.tool web/public/cultura.json

# Ver archivos
ls -la web/public/
head -50 web/public/beneficios.json
head -50 web/public/cultura.json
```

### Archivos Clave

| Archivo | Propósito |
|---------|-----------|
| `scraper/scraper.py` | Scraper principal de bancos |
| `scraper/cultura.py` | Scraper de eventos culturales |
| `web/app/page.tsx` | Página de beneficios |
| `web/app/cultura/page.tsx` | Página de cultura |
| `web/public/beneficios.json` | Datos de bancos |
| `web/public/cultura.json` | Datos culturales |
| `iniciar_todo.command` | Script de inicio completo |

### URLs de Fuentes

- **ChileCultura**: https://chilecultura.gob.cl/events/search/
- **MNBA**: https://www.mnba.gob.cl/cartelera/proximos
- **GAM**: https://gam.cl/programacion/
- **Teatro Municipal**: https://municipal.cl/espectaculos/
- **Keai**: https://keai.cl/

---

## Notas de Implementación

### Regiones y Comunas

Hardcoded en `scraper/cultura.py`:

```python
REGIONES_COMUNAS = {
    "Metropolitana": ["Santiago", "Providencia", "Las Condes", ...],
    "Valparaíso": ["Valparaíso", "Viña del Mar", ...],
    # ... 16 regiones en total
}
```

### Categorías de Beneficios

Detectadas automáticamente por `categorizar_beneficio()`:

- Entretenimiento
- Viajes
- Gastronomía
- Retail
- Salud
- Educación
- Transporte

### Tipos de Eventos Culturales

- Exposición
- Música
- Teatro
- Cine
- Taller
- Visita
- Experiencia
- Artes visuales

---

## Optimizaciones

### Performance

- **Limitar eventos**: Máximo 100 eventos culturales
- **Filtrado client-side**: Mejor UX, menos carga al servidor
- **Lazy loading**: Para imágenes (futuro)

### Cache

- **24h cache**: Archivos JSON se regeneran con scraper
- **Static JSON**: Sirve desde `public/` sin procesamiento

---

## Licencia

Este proyecto es un desarrollo personal para demostración de scraping y desarrollo web.

---

**Última actualización:** 2026-01-29
**Versión:** 1.0.0
