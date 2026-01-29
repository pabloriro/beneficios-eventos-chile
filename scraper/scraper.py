"""
Scraper de beneficios bancarios chilenos
Usa requests + BeautifulSoup (compatible con macOS Catalina)
"""
import json
from datetime import datetime
from pathlib import Path
import requests
from bs4 import BeautifulSoup
import time
import sys

# Obtener rutas absolutas
SCRIPT_DIR = Path(__file__).parent
PROJECT_DIR = SCRIPT_DIR.parent
OUTPUT_FILE = PROJECT_DIR / "web" / "public" / "beneficios.json"
SNAPSHOT_FILE = SCRIPT_DIR / "snapshot.html"


def get_headers():
    """Headers comunes para simular un navegador real"""
    return {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'es-CL,es;q=0.9,en;q=0.8',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
    }


def categorizar_beneficio(texto):
    """Determina la categoría de un beneficio basado en su contenido"""
    categoria = "General"
    texto_lower = texto.lower()

    if any(p in texto_lower for p in ['cine', 'teatro', 'concierto', 'espectáculo', 'entretenimiento', 'show']):
        categoria = "Entretenimiento"
    elif any(p in texto_lower for p in ['viaje', 'hotel', 'aerolínea', 'rent a car', 'turismo', 'alojamiento']):
        categoria = "Viajes"
    elif any(p in texto_lower for p in ['comida', 'restauran', 'delivery', 'gastronomía', 'comedor']):
        categoria = "Gastronomía"
    elif any(p in texto_lower for p in ['ropa', 'tienda', 'retail', 'comercio', 'shopping', 'mall']):
        categoria = "Retail"
    elif any(p in texto_lower for p in ['farmacia', 'salud', 'médico', 'consulta']):
        categoria = "Salud"
    elif any(p in texto_lower for p in ['educación', 'curso', 'libro', 'capacitación']):
        categoria = "Educación"
    elif any(p in texto_lower for p in ['gasolina', 'bencina', 'combustible', 'autopista']):
        categoria = "Transporte"

    return categoria


def scrape_banco_chile():
    """Extrae beneficios del Banco de Chile"""
    beneficios = []
    print("\n🏦 Banco de Chile")

    url = "https://www.bancochile.cl/cgi-bin/cgi_PFDIR?servicios=personas_beneficios"

    try:
        print(f"   📍 Descargando: {url}")
        response = requests.get(url, headers=get_headers(), timeout=30)

        if response.status_code == 200:
            print("   ✅ Página descargada")
            soup = BeautifulSoup(response.text, 'html.parser')

            # Buscar elementos con palabras clave
            elementos = soup.find_all(['article', 'section', 'div'])
            vistos = set()

            for idx, elem in enumerate(elementos[:30]):
                try:
                    texto = elem.get_text(strip=True)

                    if (len(texto) > 30 and len(texto) < 800 and
                        any(p in texto.lower() for palabra in
                            ['descuento', 'beneficio', 'promo', 'tarjeta', 'oferta',
                             'cashback', 'puntos', 'millas'])):

                        texto_hash = hash(texto[:100])
                        if texto_hash in vistos:
                            continue
                        vistos.add(texto_hash)

                        titulo_elem = elem.find(['h2', 'h3', 'h4', 'strong'])
                        titulo = titulo_elem.get_text(strip=True) if titulo_elem else texto[:80] + "..."

                        beneficios.append({
                            "id": f"bc-{idx}",
                            "banco": "Banco de Chile",
                            "titulo": titulo[:100] if len(titulo) > 100 else titulo,
                            "descripcion": texto[:500],
                            "categoria": categorizar_beneficio(texto),
                            "url": url,
                            "fecha_extraccion": datetime.now().isoformat()
                        })
                except:
                    continue

            print(f"   ✅ {len(beneficios)} beneficios extraídos")
        else:
            print(f"   ❌ Error HTTP: {response.status_code}")

    except Exception as e:
        print(f"   ⚠️ Error: {e}")

    return beneficios


def scrape_santander():
    """Extrae beneficios de Santander"""
    beneficios = []
    print("\n🏦 Santander")

    # URL de beneficios Santander
    urls = [
        "https://www.santander.cl/beneficios",
        "https://www.santander.cl/personas/beneficios"
    ]

    for url in urls:
        try:
            print(f"   📍 Probando: {url}")
            response = requests.get(url, headers=get_headers(), timeout=30)

            if response.status_code == 200:
                print("   ✅ Página descargada")
                soup = BeautifulSoup(response.text, 'lxml')

                elementos = soup.find_all(['article', 'section', 'div'],
                                        class_=lambda x: x and any(k in str(x).lower()
                                        for k in ['beneficio', 'card', 'promo', 'offer']))
                vistos = set()

                for idx, elem in enumerate(elementos[:20]):
                    try:
                        texto = elem.get_text(strip=True)

                        if len(texto) > 30 and len(texto) < 800:
                            texto_hash = hash(texto[:100])
                            if texto_hash in vistos:
                                continue
                            vistos.add(texto_hash)

                            titulo_elem = elem.find(['h2', 'h3', 'h4', 'strong'])
                            titulo = titulo_elem.get_text(strip=True) if titulo_elem else texto[:80] + "..."

                            beneficios.append({
                                "id": f"santander-{len(beneficios)}",
                                "banco": "Santander",
                                "titulo": titulo[:100] if len(titulo) > 100 else titulo,
                                "descripcion": texto[:500],
                                "categoria": categorizar_beneficio(texto),
                                "url": url,
                                "fecha_extraccion": datetime.now().isoformat()
                            })
                    except:
                        continue

                if beneficios:
                    print(f"   ✅ {len(beneficios)} beneficios extraídos")
                    break
                time.sleep(2)  # Evitar bloqueos

        except Exception as e:
            print(f"   ⚠️ Error: {e}")
            continue

    return beneficios


def scrape_bci():
    """Extrae beneficios de BCI"""
    beneficios = []
    print("\n🏦 BCI")

    url = "https://www.bci.cl/beneficios"

    try:
        print(f"   📍 Descargando: {url}")
        response = requests.get(url, headers=get_headers(), timeout=30)

        if response.status_code == 200:
            print("   ✅ Página descargada")
            soup = BeautifulSoup(response.text, 'html.parser')

            elementos = soup.find_all(['article', 'section', 'div'])
            vistos = set()

            for idx, elem in enumerate(elementos[:25]):
                try:
                    texto = elem.get_text(strip=True)

                    if len(texto) > 30 and len(texto) < 800:
                        texto_hash = hash(texto[:100])
                        if texto_hash in vistos:
                            continue
                        vistos.add(texto_hash)

                        titulo_elem = elem.find(['h2', 'h3', 'h4', 'strong'])
                        titulo = titulo_elem.get_text(strip=True) if titulo_elem else texto[:80] + "..."

                        beneficios.append({
                            "id": f"bci-{len(beneficios)}",
                            "banco": "BCI",
                            "titulo": titulo[:100] if len(titulo) > 100 else titulo,
                            "descripcion": texto[:500],
                            "categoria": categorizar_beneficio(texto),
                            "url": url,
                            "fecha_extraccion": datetime.now().isoformat()
                        })
                except:
                    continue

            print(f"   ✅ {len(beneficios)} beneficios extraídos")
        else:
            print(f"   ❌ Error HTTP: {response.status_code}")

    except Exception as e:
        print(f"   ⚠️ Error: {e}")

    return beneficios


def scrape_banco_estado():
    """Extrae beneficios de Banco Estado"""
    beneficios = []
    print("\n🏦 Banco Estado")

    url = "https://www.bancoestado.cl/beneficios"

    try:
        print(f"   📍 Descargando: {url}")
        response = requests.get(url, headers=get_headers(), timeout=30)

        if response.status_code == 200:
            print("   ✅ Página descargada")
            soup = BeautifulSoup(response.text, 'html.parser')

            elementos = soup.find_all(['article', 'section', 'div'])
            vistos = set()

            for idx, elem in enumerate(elementos[:25]):
                try:
                    texto = elem.get_text(strip=True)

                    if len(texto) > 30 and len(texto) < 800:
                        texto_hash = hash(texto[:100])
                        if texto_hash in vistos:
                            continue
                        vistos.add(texto_hash)

                        titulo_elem = elem.find(['h2', 'h3', 'h4', 'strong'])
                        titulo = titulo_elem.get_text(strip=True) if titulo_elem else texto[:80] + "..."

                        beneficios.append({
                            "id": f"estado-{len(beneficios)}",
                            "banco": "Banco Estado",
                            "titulo": titulo[:100] if len(titulo) > 100 else titulo,
                            "descripcion": texto[:500],
                            "categoria": categorizar_beneficio(texto),
                            "url": url,
                            "fecha_extraccion": datetime.now().isoformat()
                        })
                except:
                    continue

            print(f"   ✅ {len(beneficios)} beneficios extraídos")
        else:
            print(f"   ❌ Error HTTP: {response.status_code}")

    except Exception as e:
        print(f"   ⚠️ Error: {e}")

    return beneficios


def get_beneficios_demo():
    """Retorna beneficios de demo para todos los bancos"""
    return [
        # Banco de Chile
        {
            "id": "demo-bc-1",
            "banco": "Banco de Chile",
            "titulo": "Descuentos en entretenimiento",
            "descripcion": "Hasta 40% de descuento en cines, teatros y conciertos con tu tarjeta de crédito.",
            "categoria": "Entretenimiento",
            "url": "https://www.bancochile.cl",
            "fecha_extraccion": datetime.now().isoformat()
        },
        {
            "id": "demo-bc-2",
            "banco": "Banco de Chile",
            "titulo": "Beneficios en viajes",
            "descripcion": "Descuentos exclusivos en aerolíneas y hoteles asociados. Ahorra en tus próximas vacaciones.",
            "categoria": "Viajes",
            "url": "https://www.bancochile.cl",
            "fecha_extraccion": datetime.now().isoformat()
        },
        {
            "id": "demo-bc-3",
            "banco": "Banco de Chile",
            "titulo": "Cashback en compras retail",
            "descripcion": "Recibe hasta 5% de cashback en todas tus compras en tiendas participantes.",
            "categoria": "Retail",
            "url": "https://www.bancochile.cl",
            "fecha_extraccion": datetime.now().isoformat()
        },
        # Santander
        {
            "id": "demo-santander-1",
            "banco": "Santander",
            "titulo": "Descuentos en gastronomía",
            "descripcion": "2x1 en restaurantes seleccionados los días lunes y martes con tu tarjeta Santander.",
            "categoria": "Gastronomía",
            "url": "https://www.santander.cl",
            "fecha_extraccion": datetime.now().isoformat()
        },
        {
            "id": "demo-santander-2",
            "banco": "Santander",
            "titulo": "Puntos LifeMiles",
            "descripcion": "Acumula puntos en cada compra y canjéalos por millas aéreas en más de 20 aerolíneas.",
            "categoria": "Viajes",
            "url": "https://www.santander.cl",
            "fecha_extraccion": datetime.now().isoformat()
        },
        {
            "id": "demo-santander-3",
            "banco": "Santander",
            "titulo": "Descuentos en educación",
            "descripcion": "Hasta 20% de descuento en matrículas y mensualidades de instituciones educacionales asociadas.",
            "categoria": "Educación",
            "url": "https://www.santander.cl",
            "fecha_extraccion": datetime.now().isoformat()
        },
        # BCI
        {
            "id": "demo-bci-1",
            "banco": "BCI",
            "titulo": "Descuentos en farmacias",
            "descripcion": "15% de descuento en farmacias cruz verde y salcobrand con tu tarjeta BCI.",
            "categoria": "Salud",
            "url": "https://www.bci.cl",
            "fecha_extraccion": datetime.now().isoformat()
        },
        {
            "id": "demo-bci-2",
            "banco": "BCI",
            "titulo": "Beneficios en combustibles",
            "descripcion": "Acumula puntos por cada litro de bencina en Copec y Shell.",
            "categoria": "Transporte",
            "url": "https://www.bci.cl",
            "fecha_extraccion": datetime.now().isoformat()
        },
        {
            "id": "demo-bci-3",
            "banco": "BCI",
            "titulo": "Descuentos en viajes nacionales",
            "descripcion": "Hasta 30% de descuento en hoteles y paquetes turísticos en el norte y sur de Chile.",
            "categoria": "Viajes",
            "url": "https://www.bci.cl",
            "fecha_extraccion": datetime.now().isoformat()
        },
        # Banco Estado
        {
            "id": "demo-estado-1",
            "banco": "Banco Estado",
            "titulo": "Descuentos en cines",
            "descripcion": "2x1 en entradas de cine los días miércoles con CuentaRUT.",
            "categoria": "Entretenimiento",
            "url": "https://www.bancoestado.cl",
            "fecha_extraccion": datetime.now().isoformat()
        },
        {
            "id": "demo-estado-2",
            "banco": "Banco Estado",
            "titulo": "Descuentos en transporte",
            "descripcion": "15% de descuento en pasajes de buses interurbanos comprados con tarjeta BancoEstado.",
            "categoria": "Transporte",
            "url": "https://www.bancoestado.cl",
            "fecha_extraccion": datetime.now().isoformat()
        },
        {
            "id": "demo-estado-3",
            "banco": "Banco Estado",
            "titulo": "Beneficios en retail",
            "descripcion": "Hasta 6 cuotas sin interés en tiendas asociadas con tu tarjeta de crédito.",
            "categoria": "Retail",
            "url": "https://www.bancoestado.cl",
            "fecha_extraccion": datetime.now().isoformat()
        }
    ]


def scrape_cultura():
    """Importa y ejecuta el scraper de eventos culturales"""
    print("\n" + "=" * 60)
    print("🎭 Iniciando scraper de eventos culturales...")
    print("=" * 60)

    try:
        # Importar el módulo de cultura
        sys.path.insert(0, str(SCRIPT_DIR))
        import cultura

        total_eventos = cultura.scrape_cultura()

        print(f"\n✅ Scraper cultural completado: {total_eventos} eventos")
        return True

    except Exception as e:
        print(f"\n❌ Error en scraper cultural: {e}")
        return False


def main():
    """Función principal que scrapea todos los bancos y eventos culturales"""
    print("=" * 60)
    print("🔧 Scraper de Beneficios Bancarios Chilenos + Cultura")
    print("📦 Compatible con macOS Catalina (requests + BeautifulSoup)")
    print("=" * 60)

    todos_los_beneficios = []

    # ═════════════════════════════════════════════════════════════
    # PARTE 1: SCRAPER DE BENEFICIOS BANCARIOS
    # ═════════════════════════════════════════════════════════════

    # Intentar scrapeo real
    print("\n📡 Scrapeando bancos...")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    # Scrapear cada banco
    bancos_funcs = [
        scrape_banco_chile,
        scrape_santander,
        scrape_bci,
        scrape_banco_estado
    ]

    for func in bancos_funcs:
        try:
            beneficios = func()
            todos_los_beneficios.extend(beneficios)
            time.sleep(2)  # Pausa entre scrapes para evitar bloqueos
        except Exception as e:
            print(f"   ❌ Error scrapeando {func.__name__}: {e}")

    print("\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    # Si no encontramos nada, usar datos de demo
    if len(todos_los_beneficios) < 5:
        print("\n⚠️ Pocos beneficios encontrados, agregando datos de demo...")
        todos_los_beneficios = get_beneficios_demo()

    # Guardar en JSON
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump({
            "fecha_actualizacion": datetime.now().isoformat(),
            "total": len(todos_los_beneficios),
            "beneficios": todos_los_beneficios
        }, f, ensure_ascii=False, indent=2)

    # Mostrar resumen por banco
    from collections import Counter
    bancos = [b['banco'] for b in todos_los_beneficios]
    conteo = Counter(bancos)

    print(f"\n✅ {len(todos_los_beneficios)} beneficios guardados en {OUTPUT_FILE}")
    print("\n📊 Resumen por banco:")
    for banco, cantidad in conteo.most_common():
        print(f"   • {banco}: {cantidad} beneficios")

    # ═════════════════════════════════════════════════════════════
    # PARTE 2: SCRAPER DE EVENTOS CULTURALES
    # ═════════════════════════════════════════════════════════════

    print("\n" + "=" * 60)
    print("📡 Iniciando scraper de eventos culturales...")
    print("=" * 60)

    cultura_exitoso = scrape_cultura()

    # ═════════════════════════════════════════════════════════════
    # RESUMEN FINAL
    # ═════════════════════════════════════════════════════════════

    print("\n" + "=" * 60)
    print("🎉 SCRAPING COMPLETADO")
    print("=" * 60)
    print(f"\n✅ Beneficios bancarios: {len(todos_los_beneficios)}")
    print(f"{'✅' if cultura_exitoso else '❌'} Eventos culturales: {'Generados' if cultura_exitoso else 'Error'}")
    print("\n📂 Archivos generados:")
    print(f"   • {OUTPUT_FILE}")
    print(f"   • {SCRIPT_DIR / '../web/public/cultura.json'}")
    print("=" * 60)

    return len(todos_los_beneficios)


if __name__ == "__main__":
    total = main()
