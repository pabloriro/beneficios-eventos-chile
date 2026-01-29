#!/bin/bash

# Colores para output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}╔════════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║     Beneficiate - Script de Prueba del Scraper           ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════════════╝${NC}"
echo ""

# Obtener la ruta del script
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
SCRAPER_DIR="$SCRIPT_DIR/scraper"

echo -e "${YELLOW}📂 Directorio del proyecto:${NC} $SCRIPT_DIR"
echo -e "${YELLOW}📂 Directorio del scraper:${NC} $SCRAPER_DIR"
echo ""

# Cambiar al directorio del scraper
cd "$SCRAPER_DIR"

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}PASO 1: Verificar Python 3.11${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

if command -v python3.11 &> /dev/null; then
    PYTHON_VERSION=$(python3.11 --version)
    echo -e "${GREEN}✅ Python 3.11 encontrado:${NC} $PYTHON_VERSION"
else
    echo -e "${RED}❌ Python 3.11 no encontrado${NC}"
    echo -e "${YELLOW}💡 Instálalo con: brew install python@3.11${NC}"
    echo -e "${YELLOW}   o descárgalo desde: https://www.python.org/downloads/${NC}"
fi
echo ""

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}PASO 2: Crear/Activar entorno virtual${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

if [ ! -d "venv" ]; then
    echo -e "${YELLOW}📦 Creando entorno virtual...${NC}"
    python3.11 -m venv venv
    if [ $? -eq 0 ]; then
        echo -e "${GREEN}✅ Entorno virtual creado${NC}"
    else
        echo -e "${RED}❌ Error al crear entorno virtual${NC}"
        read -p "Presiona Enter para salir..."
        exit 1
    fi
else
    echo -e "${GREEN}✅ Entorno virtual ya existe${NC}"
fi
echo ""

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}PASO 3: Activar entorno virtual${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

source venv/bin/activate
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Entorno virtual activado${NC}"
    echo -e "${YELLOW}📍 Python en uso:${NC} $(which python)"
else
    echo -e "${RED}❌ Error al activar entorno virtual${NC}"
    read -p "Presiona Enter para salir..."
    exit 1
fi
echo ""

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}PASO 4: Instalar dependencias Python${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

pip install -r requirements.txt
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Dependencias instaladas${NC}"
else
    echo -e "${RED}❌ Error al instalar dependencias${NC}"
    read -p "Presiona Enter para salir..."
    exit 1
fi
echo ""

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}PASO 5: Instalar navegador Chromium (Playwright)${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${YELLOW}⚠️  Esto puede tardar varios minutos...${NC}"
echo ""

playwright install chromium
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✅ Chromium instalado correctamente${NC}"
else
    echo -e "${RED}❌ Error al instalar Chromium${NC}"
    echo -e "${YELLOW}💡 Intenta ejecutar manualmente: playwright install --force chromium${NC}"
    read -p "Presiona Enter para salir..."
    exit 1
fi
echo ""

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}PASO 6: Ejecutar scraper de prueba${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${YELLOW}🚀 Abriendo navegador...${NC}"
echo -e "${YELLOW}💡 Se abrirá una ventana de Chromium${NC}"
echo -e "${YELLOW}💡 No la cierres hasta que termine el script${NC}"
echo ""

python test_scraper.py
SCRAPER_EXIT_CODE=$?

echo ""
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}RESULTADOS${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

if [ $SCRAPER_EXIT_CODE -eq 0 ]; then
    echo -e "${GREEN}✅ Scraper ejecutado correctamente${NC}"
    echo ""

    # Verificar archivos generados
    if [ -f "snapshot.html" ]; then
        FILE_SIZE=$(du -h snapshot.html | cut -f1)
        echo -e "${GREEN}✅ Snapshot creado:${NC} snapshot.html ($FILE_SIZE)"
        echo -e "${YELLOW}   📂 Ruta: $SCRAPER_DIR/snapshot.html${NC}"
    fi

    if [ -f "screenshot.png" ]; then
        FILE_SIZE=$(du -h screenshot.png | cut -f1)
        echo -e "${GREEN}✅ Screenshot creado:${NC} screenshot.png ($FILE_SIZE)"
        echo -e "${YELLOW}   📂 Ruta: $SCRAPER_DIR/screenshot.png${NC}"
    fi
else
    echo -e "${RED}❌ El scraper falló con código de salida: $SCRAPER_EXIT_CODE${NC}"
fi

echo ""
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}🎯 Próximos pasos:${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${YELLOW}1. Revisa el archivo snapshot.html para ver la estructura HTML${NC}"
echo -e "${YELLOW}2. Abre screenshot.png para ver cómo se ve la página${NC}"
echo -e "${YELLOW}3. Cuéntame qué encontraste para programar el scraper específico${NC}"
echo ""
echo -e "${YELLOW}💡 Para ejecutar el scraper nuevamente:${NC}"
echo -e "   cd $SCRAPER_DIR"
echo -e "   source venv/bin/activate"
echo -e "   python test_scraper.py"
echo ""

echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}✨ Proceso completado${NC}"
echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

read -p "Presiona Enter para cerrar..."
