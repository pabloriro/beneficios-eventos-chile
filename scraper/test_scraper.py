"""
Scraper básico para probar acceso a beneficios del Banco de Chile
"""
import asyncio
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup


async def scrape_banco_chile():
    """
    Intenta acceder a la página de beneficios del Banco de Chile
    """
    print("🚀 Iniciando scraper...")

    async with async_playwright() as p:
        # Usar Chromium que es más compatible con macOS Catalina
        print("🌐 Abriendo navegador Chromium...")
        browser = await p.chromium.launch(
            headless=False,  # Ver el navegador abrirse
            slow_mo=1000  # Ir más lento para ver qué pasa
        )

        context = await browser.new_context(
            viewport={'width': 1280, 'height': 720},
            user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        )

        page = await context.new_page()

        try:
            # URL de beneficios del Banco de Chile
            url = "https://www.bancochile.cl/cgi-bin/cgi_PFDIR?servicios=personas_beneficios"
            print(f"📍 Navegando a: {url}")

            await page.goto(url, wait_until="networkidle", timeout=30000)
            print("✅ Página cargada")

            # Esperar un poco para ver el contenido
            await asyncio.sleep(3)

            # Obtener el HTML
            html = await page.content()
            soup = BeautifulSoup(html, 'html.parser')

            # Información básica
            title = await page.title()
            print(f"\n📄 Título: {title}")
            print(f"📏 Tamaño HTML: {len(html)} caracteres")

            # Guardar snapshot para inspección
            with open('/Users/pabloriquelme/Desktop/respaldo offline/programacion/beneficiate/scraper/snapshot.html', 'w', encoding='utf-8') as f:
                f.write(html)
            print("💾 Snapshot guardado en scraper/snapshot.html")

            # Screenshot
            await page.screenshot(path='/Users/pabloriquelme/Desktop/respaldo offline/programacion/beneficiate/scraper/screenshot.png')
            print("📸 Screenshot guardado en scraper/screenshot.png")

            # Buscar elementos típicos de beneficios
            print("\n🔍 Buscando elementos de beneficios...")

            # Buscar palabras clave
            keywords = ['beneficio', 'descuento', 'promoción', 'oferta', 'tarjeta']
            found_keywords = []
            for keyword in keywords:
                if keyword.lower() in soup.get_text().lower():
                    found_keywords.append(keyword)

            if found_keywords:
                print(f"✅ Palabras clave encontradas: {', '.join(found_keywords)}")
            else:
                print("⚠️  No se encontraron palabras clave de beneficios")

        except Exception as e:
            print(f"❌ Error: {e}")
            import traceback
            traceback.print_exc()

        finally:
            await browser.close()
            print("\n👋 Navegador cerrado")


if __name__ == "__main__":
    asyncio.run(scrape_banco_chile())
