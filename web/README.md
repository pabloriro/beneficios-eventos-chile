# Beneficiate Web

Aplicación web Next.js para mostrar beneficios bancarios y eventos culturales de Chile.

## Tecnologías

- Next.js 14 (App Router)
- React 18
- TypeScript
- Tailwind CSS 4

## Estructura

```
app/
├── page.tsx            # Home - Beneficios Bancarios
├── layout.tsx          # Layout raíz
├── globals.css         # Estilos globales
└── cultura/
    ├── page.tsx        # Eventos Culturales
    └── layout.tsx      # Layout cultura

public/
├── beneficios.json     # Datos de bancos (generado)
└── cultura.json        # Datos culturales (generado)
```

## Inicio Rápido

```bash
# Instalar dependencias
npm install

# Modo desarrollo
npm run dev

# Abrir http://localhost:3000
```

## Páginas

### `/` - Beneficios Bancarios

Muestra beneficios de:
- Banco de Chile
- Santander
- BCI
- Banco Estado

**Características:**
- Filtrado por banco
- Categorización automática
- Tarjetas con hover effects
- Responsive design

**Colores:**
- Banco de Chile: azul
- Santander: rojo
- BCI: amarillo
- Banco Estado: verde

### `/cultura` - Eventos Culturales

Muestra eventos de todas las regiones de Chile.

**Características:**
- Selector de región (16 regiones)
- Selector de comuna (dinámico según región)
- Filtrado por tipo (Exposición, Música, Teatro, Cine, etc.)
- Filtrado por fecha (hoy, esta semana, este mes)
- Tarjetas con imágenes
- Links a detalles de eventos

**Colores por tipo:**
- Exposición: púrpura
- Música: rosa
- Teatro: azul
- Cine: naranja
- Taller: verde
- Visita: teal

## Componentes

### Estados React

**Beneficios (`page.tsx`):**
```typescript
const [data, setData] = useState<BeneficiosData | null>(null);
const [filtroBanco, setFiltroBanco] = useState<string | null>(null);
const [loading, setLoading] = useState(true);
```

**Cultura (`cultura/page.tsx`):**
```typescript
const [selectedRegion, setSelectedRegion] = useState<string | null>(null);
const [selectedComuna, setSelectedComuna] = useState<string | null>(null);
const [filtroTipo, setFiltroTipo] = useState<string | null>(null);
const [filtroFecha, setFiltroFecha] = useState<string | null>(null);
```

## Datos

### Beneficios (`beneficios.json`)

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
```

### Eventos Culturales (`cultura.json`)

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
```

## Estilos

### Clases de Tailwind Utilizadas

**Layout:**
- `min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100` (home)
- `min-h-screen bg-gradient-to-br from-purple-50 to-pink-100` (cultura)
- `max-w-7xl mx-auto px-4 py-8 sm:px-6 lg:px-8`

**Tarjetas:**
- `bg-white rounded-lg shadow-md hover:shadow-xl transition-all duration-300`
- `border-t-4` para indicar banco

**Badges:**
- `inline-flex items-center px-3 py-1 rounded-full text-xs font-medium`
- Colores según banco o tipo

**Grid:**
- `grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6`

## Deployment

### Vercel

```bash
# Instalar Vercel CLI
npm i -g vercel

# Deploy
vercel
```

### Netlify

```bash
# Build command
npm run build

# Publish directory
web/.next
```

## Scripts

```json
{
  "dev": "next dev",
  "build": "next build",
  "start": "next start",
  "lint": "eslint"
}
```

## Troubleshooting

### Los datos no cargan

1. Verifica que los archivos JSON existan:
   ```bash
   ls -la public/
   ```

2. Ejecuta los scrapers primero:
   ```bash
   cd ../scraper
   python scraper.py
   python cultura.py
   ```

### Las imágenes no cargan

- Verifica tu conexión a internet
- Las imágenes vienen de picsum.photos
- Algunos servicios de imágenes pueden tener rate limiting

### Errores de TypeScript

```bash
# Limpiar cache
rm -rf .next

# Reinstalar dependencias
rm -rf node_modules package-lock.json
npm install
```

## Desarrollo

### Agregar nueva página

1. Crear carpeta en `app/`
2. Agregar `page.tsx`
3. Opcional: agregar `layout.tsx`

### Modificar filtros

Los filtros están implementados como hooks de estado:

```typescript
// Agregar nuevo filtro
const [nuevoFiltro, setNuevoFiltro] = useState<string | null>(null);

// Aplicar en filtrado
const datosFiltrados = data.filter(item => {
  if (nuevoFiltro && item.campo !== nuevoFiltro) return false;
  return true;
});
```

## Performance

- **Client-side filtering**: Mejor UX
- **Static JSON**: Sin procesamiento de servidor
- **Lazy loading**: Para imágenes (futuro)
- **Responsive images**: Con `next/image` (futuro)

## Learn More

- [Next.js Documentation](https://nextjs.org/docs)
- [Tailwind CSS Documentation](https://tailwindcss.com/docs)
- [React Documentation](https://react.dev)
