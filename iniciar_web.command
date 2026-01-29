#!/bin/bash

# Colores para output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}╔════════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║     Beneficiate - Iniciar Web Next.js                    ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════════════╝${NC}"
echo ""

# Obtener la ruta del script
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
WEB_DIR="$SCRIPT_DIR/web"

echo -e "${YELLOW}📂 Directorio del proyecto:${NC} $SCRIPT_DIR"
echo -e "${YELLOW}📂 Directorio web:${NC} $WEB_DIR"
echo ""

# Cambiar al directorio web
cd "$WEB_DIR"

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}VERIFICANDO DEPENDENCIAS${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

if [ ! -d "node_modules" ]; then
    echo -e "${YELLOW}📦 Instalando dependencias...${NC}"
    echo -e "${YELLOW}⚠️  Esto puede tardar varios minutos...${NC}"
    npm install

    if [ $? -eq 0 ]; then
        echo -e "${GREEN}✅ Dependencias instaladas${NC}"
    else
        echo -e "${RED}❌ Error al instalar dependencias${NC}"
        read -p "Presiona Enter para salir..."
        exit 1
    fi
else
    echo -e "${GREEN}✅ Dependencias ya instaladas${NC}"
fi
echo ""

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}INICIANDO SERVIDOR DE DESARROLLO${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}✅ Servidor iniciado${NC}"
echo ""
echo -e "${YELLOW}📍 Abre en tu navegador:${NC}"
echo -e "${BLUE}   http://localhost:3000${NC}"
echo ""
echo -e "${YELLOW}💡 Para detener el servidor:${NC}"
echo -e "   Presiona Ctrl+C en esta terminal"
echo ""
echo -e "${YELLOW}💡 Para cerrar y reiniciar:${NC}"
echo -e "   Presiona Ctrl+C, luego cierra esta ventana"
echo -e "   y ejecuta nuevamente este script"
echo ""
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

# Iniciar el servidor
npm run dev
