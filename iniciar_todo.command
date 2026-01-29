#!/bin/bash

# Colores para output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}╔════════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║     Beneficiate - MVP Completo                           ║${NC}"
echo -e "${BLUE}║     Scraper + Web en un solo comando                     ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════════════╝${NC}"
echo ""

# Obtener la ruta del script
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
SCRAPER_DIR="$SCRIPT_DIR/scraper"
WEB_DIR="$SCRIPT_DIR/web"

echo -e "${YELLOW}📂 Directorio del proyecto:${NC} $SCRIPT_DIR"
echo ""

# ═════════════════════════════════════════════════════════════
# PARTE 1: CONFIGURAR Y EJECUTAR SCRAPER
# ═════════════════════════════════════════════════════════════

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}PARTE 1: SCRAPER - Extrayendo beneficios${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

cd "$SCRAPER_DIR"

# Paso 1: Verificar Python 3.11
if command -v python3.11 &> /dev/null; then
    PYTHON_VERSION=$(python3.11 --version)
    echo -e "${GREEN}✅ Python 3.11:${NC} $PYTHON_VERSION"
else
    echo -e "${RED}❌ Python 3.11 no encontrado${NC}"
    echo -e "${YELLOW}💡 Instálalo con: brew install python@3.11${NC}"
    read -p "Presiona Enter para salir..."
    exit 1
fi

# Paso 2: Crear/activar entorno virtual
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}📦 Creando entorno virtual...${NC}"
    python3.11 -m venv venv
fi

source venv/bin/activate
echo -e "${GREEN}✅ Entorno virtual activado${NC}"

# Paso 3: Instalar dependencias
if [ ! -f "venv/.installed" ]; then
    echo -e "${YELLOW}📦 Instalando dependencias Python...${NC}"
    pip install -q -r requirements.txt
    touch venv/.installed
    echo -e "${GREEN}✅ Dependencias instaladas${NC}"
else
    echo -e "${GREEN}✅ Dependencias ya instaladas${NC}"
fi

echo ""
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}EJECUTANDO SCRAPER...${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

python scraper.py
SCRAPER_EXIT=$?

echo ""

if [ $SCRAPER_EXIT -eq 0 ]; then
    echo -e "${GREEN}✅ Scraper completado${NC}"

    # Verificar que se crearon los archivos JSON
    if [ -f "$WEB_DIR/public/beneficios.json" ]; then
        JSON_SIZE=$(du -h "$WEB_DIR/public/beneficios.json" | cut -f1)
        echo -e "${GREEN}✅ JSON beneficios:${NC} web/public/beneficios.json ($JSON_SIZE)"
    else
        echo -e "${RED}❌ No se creó el archivo beneficios.json${NC}"
        read -p "Presiona Enter para salir..."
        exit 1
    fi

    if [ -f "$WEB_DIR/public/cultura.json" ]; then
        JSON_SIZE=$(du -h "$WEB_DIR/public/cultura.json" | cut -f1)
        echo -e "${GREEN}✅ JSON cultura:${NC} web/public/cultura.json ($JSON_SIZE)"
    else
        echo -e "${YELLOW}⚠️  No se creó el archivo cultura.json (puede ser normal si falló el scraper cultural)${NC}"
    fi
else
    echo -e "${RED}❌ Error en el scraper${NC}"
    read -p "Presiona Enter para salir..."
    exit 1
fi

echo ""
echo ""

# ═════════════════════════════════════════════════════════════
# PARTE 2: INICIAR WEB
# ═════════════════════════════════════════════════════════════

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}PARTE 2: WEB - Iniciando servidor${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

cd "$WEB_DIR"

# Verificar dependencias
if [ ! -d "node_modules" ]; then
    echo -e "${YELLOW}📦 Instalando dependencias npm...${NC}"
    echo -e "${YELLOW}⚠️  Esto puede tardar varios minutos...${NC}"
    npm install --silent
    echo -e "${GREEN}✅ Dependencias instaladas${NC}"
else
    echo -e "${GREEN}✅ Dependencias ya instaladas${NC}"
fi

echo ""
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}🎉 ¡TODO LISTO!${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""
echo -e "${GREEN}✅ Scraper ejecutado y datos generados${NC}"
echo -e "${GREEN}✅ Servidor web iniciándose${NC}"
echo ""
echo -e "${YELLOW}📍 Abre en tu navegador:${NC}"
echo -e "${BLUE}   http://localhost:3000${NC}"
echo ""
echo -e "${YELLOW}💡 Presiona Ctrl+C para detener el servidor${NC}"
echo ""
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

# Iniciar el servidor
npm run dev
