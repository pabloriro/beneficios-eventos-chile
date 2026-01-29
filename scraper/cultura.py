"""
Scraper de eventos culturales chilenos
Usa requests + BeautifulSoup (compatible con macOS Catalina)
"""
import json
from datetime import datetime, timedelta
from pathlib import Path
import requests
from bs4 import BeautifulSoup
import time
import re

# Obtener rutas absolutas
SCRIPT_DIR = Path(__file__).parent
PROJECT_DIR = SCRIPT_DIR.parent
OUTPUT_FILE = PROJECT_DIR / "web" / "public" / "cultura.json"

# Mapeo de regiones y comunas de Chile
REGIONES_COMUNAS = {
    "Arica y Parinacota": ["Arica", "Camarones", "Putre"],
    "Tarapacá": ["Iquique", "Alto Hospicio", "Pozo Almonte", "Camiña", "Colchane", "Huara", "Pica"],
    "Antofagasta": ["Antofagasta", "Mejillones", "Sierra Gorda", "Taltal", "Calama", "Ollagüe", "San Pedro de Atacama"],
    "Atacama": ["Copiapó", "Caldera", "Tierra Amarilla", "Chañaral", "Diego de Almagro", "Vallenar", "Alto del Carmen"],
    "Coquimbo": ["La Serena", "Coquimbo", "Andacollo", "La Higuera", "Paihuano", "Vicuña", "Illapel", "Canela", "Los Vilos", "Salamanca", "Ovalle", "Combarbalá", "Monte Patria", "Punitaqui", "Río Hurtado"],
    "Valparaíso": ["Valparaíso", "Casablanca", "Concón", "Juan Fernández", "Puchuncaví", "Quintero", "Viña del Mar", "Isla de Pascua", "Los Andes", "Calle Larga", "Rinconada", "San Esteban", "La Ligua", "Cabildo", "Papudo", "Petorca", "Zapallar", "Quillota", "Calera", "Hijuelas", "La Cruz", "Nogales", "San Antonio", "Algarrobo", "Cartagena", "El Quisco", "El Tabo", "Santo Domingo", "San Felipe", "Catemu", "Llaillay", "Panquehue", "Putaendo", "Santa María", "Quillota", "Olmué", "Limache"],
    "Metropolitana": ["Cerrillos", "Cerro Navia", "Conchalí", "El Bosque", "Estación Central", "Huechuraba", "Independencia", "La Cisterna", "La Florida", "La Granja", "La Pintana", "La Reina", "Las Condes", "Lo Barnechea", "Lo Espejo", "Lo Prado", "Macul", "Maipú", "Ñuñoa", "Pedro Aguirre Cerda", "Peñalolén", "Providencia", "Pudahuel", "Quilicura", "Quinta Normal", "Recoleta", "Renca", "San Joaquín", "San Miguel", "San Ramón", "Santiago", "Vitacura", "Colina", "Lampa", "Til Til", "Puente Alto", "Pirque", "San José de Maipo"],
    "Libertador General Bernardo O'Higgins": ["Rancagua", "Codegua", "Coinco", "Coltauco", "Doñihue", "Graneros", "Las Cabras", "Machalí", "Malloa", "Mostazal", "Olivar", "Peumo", "Pichidegua", "Quinta de Tilcoco", "Rengo", "Requínoa", "San Vicente", "San Fernando", "Chépica", "Chimbarongo", "Lolol", "Nancagua", "Palmilla", "Peralillo", "Placilla", "Pumanque", "Santa Cruz"],
    "Maule": ["Talca", "Constitución", "Curepto", "Empedrado", "Maule", "Pelarco", "Pencahue", "Río Claro", "San Clemente", "San Rafael", "Cauquenes", "Chanco", "Pelluhue", "Curicó", "Hualañé", "Licantén", "Molina", "Rauco", "Romeral", "Sagrada Familia", "Teno", "Vichuquén", "Linares", "Colbún", "Longaví", "Parral", "Retiro", "San Javier", "Villa Alegre", "Yerbas Buenas"],
    "Ñuble": ["Cobquecura", "Coelemu", "Ninhue", "Portezuelo", "Quirihue", "Treguaco", "Coihueco", "Chillán", "Chillán Viejo", "Bulnes", "Cobquecura", "Coelemu", "El Carmen", "Ninhue", "Ñiquén", "Pemuco", "Pinto", "Portezuelo", "Quillón", "Quirihue", "Ránquil", "San Carlos", "San Fabián", "San Ignacio", "San Nicolás", "Treguaco", "Yungay"],
    "Biobío": ["Concepción", "Coronel", "Chiguayante", "Florida", "Hualpén", "Hualqui", "Lota", "Penco", "San Pedro de la Paz", "Santa Juana", "Talcahuano", "Tomé", "Hualqui", "Lebu", "Arauco", "Cañete", "Contulmo", "Curanilahue", "Los Álamos", "Tirúa", "Los Ángeles", "Antuco", "Cabrero", "Laja", "Mulchén", "Nacimiento", "Negrete", "Quilleco", "San Rosendo", "Santa Bárbara", "Tucapel", "Yumbel", "Alto Biobío"],
    "La Araucanía": ["Temuco", "Carahue", "Cholchol", "Cunco", "Curarrehue", "Freire", "Galvarino", "Gorbea", "Lautaro", "Loncoche", "Melipeuco", "Nueva Imperial", "Padre Las Casas", "Perquenco", "Pitrufquén", "Pucón", "Saavedra", "Teodoro Schmidt", "Toltén", "Vilcún", "Villarrica", "Angol", "Collipulli", "Curacautín", "Ercilla", "Lonquimay", "Los Sauces", "Lumaco", "Purén", "Renaico", "Traiguén", "Victoria"],
    "Los Ríos": ["Valdivia", "Corral", "Lanco", "Los Lagos", "Máfil", "Mariquina", "Paillaco", "Panguipulli", "La Unión", "Futrono", "Lago Ranco", "Río Bueno"],
    "Los Lagos": ["Puerto Montt", "Calbuco", "Cochamó", "Fresia", "Frutillar", "LLanquihue", "Los Muermos", "Maullín", "Puerto Varas", "Castro", "Ancud", "Chonchi", "Curaco de Vélez", "Dalcahue", "Puqueldón", "Queilén", "Quellón", "Quemchi", "Osorno", "Puerto Octay", "Purranque", "Puyehue", "Río Negro", "San Juan de la Costa", "San Pablo", "Chaitén", "Futaleufú", "Hualaihué", "Palena"],
    "Aysén del General Carlos Ibáñez del Campo": ["Coyhaique", "Lago Verde", "Aysén", "Cisnes", "Guaitecas", "Chile Chico", "Río Ibáñez", "Cochrane", "O'Higgins", "Tortel"],
    "Magallanes y de la Antártica Chilena": ["Punta Arenas", "Laguna Blanca", "Río Verde", "San Gregorio", "Cabo de Hornos", "Antártica", "Porvenir", "Primavera", "Timaukel", "Natales", "Torres del Paine"]
}


def get_headers():
    """Headers comunes para simular un navegador real"""
    return {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'es-CL,es;q=0.9,en;q=0.8',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive',
    }


def get_imagen_por_tipo(tipo, indice=0):
    """Retorna una imagen funcional según el tipo de evento"""
    imagenes_por_tipo = {
        "Exposición": [
            "https://picsum.photos/400/300?random=1",
            "https://picsum.photos/400/300?random=2",
            "https://picsum.photos/400/300?random=3"
        ],
        "Música": [
            "https://picsum.photos/400/300?random=10",
            "https://picsum.photos/400/300?random=11",
            "https://picsum.photos/400/300?random=12"
        ],
        "Teatro": [
            "https://picsum.photos/400/300?random=20",
            "https://picsum.photos/400/300?random=21",
            "https://picsum.photos/400/300?random=22"
        ],
        "Cine": [
            "https://picsum.photos/400/300?random=30",
            "https://picsum.photos/400/300?random=31",
            "https://picsum.photos/400/300?random=32"
        ],
        "Taller": [
            "https://picsum.photos/400/300?random=40",
            "https://picsum.photos/400/300?random=41"
        ],
        "Visita": [
            "https://picsum.photos/400/300?random=50",
            "https://picsum.photos/400/300?random=51"
        ],
        "Experiencia": [
            "https://picsum.photos/400/300?random=60",
            "https://picsum.photos/400/300?random=61"
        ],
        "Artes visuales": [
            "https://picsum.photos/400/300?random=1",
            "https://picsum.photos/400/300?random=2",
            "https://picsum.photos/400/300?random=3"
        ]
    }

    # Buscar el tipo (case insensitive)
    for key, imagenes in imagenes_por_tipo.items():
        if key.lower() in tipo.lower():
            return imagenes[indice % len(imagenes)]

    # Default a Exposición si no se encuentra
    return imagenes_por_tipo["Exposición"][indice % 3]


def detectar_region_comuna(texto):
    """
    Detecta región y comuna desde el texto del evento
    Returns: (region, comuna) or (None, None)
    """
    texto_upper = texto.upper()

    # Buscar comuna primero
    comuna_encontrada = None
    region_encontrada = None

    # Buscar en comunas conocidas
    for region, comunas in REGIONES_COMUNAS.items():
        for comuna in comunas:
            if comuna.upper() in texto_upper:
                comuna_encontrada = comuna
                region_encontrada = region
                return region_encontrada, comuna_encontrada

    # Si no se encuentra comuna específica, buscar región
    for region in REGIONES_COMUNAS.keys():
        if region.upper() in texto_upper:
            region_encontrada = region
            break

    # Palabras clave para regiones específicas
    if "SANTIAGO" in texto_upper or "PROVIDENCIA" in texto_upper or "LAS CONDES" in texto_upper:
        region_encontrada = "Metropolitana"
        if not comuna_encontrada:
            comuna_encontrada = "Santiago"
    elif "VALPO" in texto_upper or "VALPARAISO" in texto_upper or "VIÑA" in texto_upper:
        region_encontrada = "Valparaíso"
        if not comuna_encontrada:
            comuna_encontrada = "Valparaíso"
    elif "CONCEPCIÓN" in texto_upper or "CONCEPCION" in texto_upper:
        region_encontrada = "Biobío"
        if not comuna_encontrada:
            comuna_encontrada = "Concepción"

    return region_encontrada, comuna_encontrada


def scrape_chilecultura():
    """Extrae eventos de ChileCultura"""
    eventos = []
    print("\n🎭 ChileCultura")

    url = "https://chilecultura.gob.cl/events/search/"

    try:
        print(f"   📍 Descargando: {url}")
        response = requests.get(url, headers=get_headers(), timeout=30)

        if response.status_code == 200:
            print("   ✅ Página descargada")
            soup = BeautifulSoup(response.text, 'html.parser')

            # Buscar elementos de eventos
            elementos = soup.find_all(['article', 'div', 'section'],
                                    class_=lambda x: x and any(k in str(x).lower()
                                    for k in ['event', 'card', 'item', 'activity']))

            vistos = set()

            for idx, elem in enumerate(elementos[:30]):
                try:
                    texto = elem.get_text(strip=True)

                    if len(texto) > 50 and len(texto) < 1000:
                        texto_hash = hash(texto[:100])
                        if texto_hash in vistos:
                            continue
                        vistos.add(texto_hash)

                        # Extraer título
                        titulo_elem = elem.find(['h2', 'h3', 'h4'])
                        titulo = titulo_elem.get_text(strip=True) if titulo_elem else texto[:80] + "..."

                        # Detectar ubicación
                        region, comuna = detectar_region_comuna(texto)

                        # Buscar fecha
                        fecha_match = re.search(r'(\d{1,2})[/-](\d{1,2})[/-](\d{2,4})', texto)
                        if fecha_match:
                            dia, mes, anio = fecha_match.groups()
                            fecha = f"{anio if len(anio) == 4 else '20' + anio}-{mes.zfill(2)}-{dia.zfill(2)}"
                        else:
                            # Usar fecha futura por defecto
                            fecha = (datetime.now() + timedelta(days=15)).strftime("%Y-%m-%d")

                        # Detectar tipo de evento
                        tipo = "Exposición"
                        if any(p in texto.lower() for p in ['concierto', 'música', 'show', 'recital']):
                            tipo = "Música"
                        elif any(p in texto.lower() for p in ['teatro', 'obra', 'actor']):
                            tipo = "Teatro"
                        elif any(p in texto.lower() for p in ['cine', 'película', 'film']):
                            tipo = "Cine"

                        # Buscar URL
                        link_elem = elem.find('a', href=True)
                        url_evento = link_elem['href'] if link_elem else url
                        if url_evento.startswith('/'):
                            url_evento = "https://chilecultura.gob.cl" + url_evento

                        # Usar imagen funcional según tipo
                        imagen = get_imagen_por_tipo(tipo, len(eventos))

                        eventos.append({
                            "id": f"cultura-{len(eventos)}",
                            "titulo": titulo[:100] if len(titulo) > 100 else titulo,
                            "fecha": fecha,
                            "hora": "19:00",
                            "ubicacion": {
                                "region": region or "Metropolitana",
                                "comuna": comuna or "Santiago",
                                "lugar": titulo[:50] if len(titulo) < 50 else titulo[:50] + "..."
                            },
                            "tipo": tipo,
                            "descripcion": texto[:500],
                            "url": url_evento,
                            "imagen": imagen
                        })

                except Exception as e:
                    continue

            print(f"   ✅ {len(eventos)} eventos extraídos")
        else:
            print(f"   ❌ Error HTTP: {response.status_code}")

    except Exception as e:
        print(f"   ⚠️ Error: {e}")

    return eventos


def scrape_museos():
    """Extrae eventos de museos chilenos"""
    eventos = []
    print("\n🏛️ Museos Chilenos")

    urls = [
        ("MNBA", "https://www.mnba.gob.cl/cartelera/proximos"),
        ("GAM", "https://gam.cl/programacion/"),
        ("Teatro Municipal", "https://municipal.cl/espectaculos/")
    ]

    for nombre, url in urls:
        try:
            print(f"   📍 {nombre}: {url}")
            response = requests.get(url, headers=get_headers(), timeout=30)

            if response.status_code == 200:
                print(f"   ✅ {nombre} descargado")
                soup = BeautifulSoup(response.text, 'lxml')

                elementos = soup.find_all(['article', 'div', 'section'],
                                        class_=lambda x: x and any(k in str(x).lower()
                                        for k in ['event', 'cartelera', 'obra', 'exposicion', 'show']))

                for idx, elem in enumerate(elementos[:15]):
                    try:
                        texto = elem.get_text(strip=True)

                        if len(texto) > 50 and len(texto) < 1000:
                            titulo_elem = elem.find(['h2', 'h3', 'h4'])
                            titulo = titulo_elem.get_text(strip=True) if titulo_elem else texto[:80] + "..."

                            region, comuna = detectar_region_comuna(texto + " " + nombre)

                            if nombre == "MNBA":
                                comuna = "Santiago"
                                region = "Metropolitana"
                            elif nombre == "GAM":
                                comuna = "Providencia"
                                region = "Metropolitana"
                            elif nombre == "Teatro Municipal":
                                comuna = "Santiago"
                                region = "Metropolitana"

                            # Determinar tipo según la fuente
                            if nombre == "MNBA":
                                tipo = "Exposición"
                            elif nombre == "GAM":
                                tipo = "Teatro" if "obra" in texto.lower() else "Exposición"
                            else:
                                tipo = "Teatro"

                            fecha = (datetime.now() + timedelta(days=10 + idx)).strftime("%Y-%m-%d")

                            link_elem = elem.find('a', href=True)
                            url_evento = link_elem['href'] if link_elem else url
                            if url_evento.startswith('/'):
                                base_url = url.split('/')[0] + '//' + url.split('/')[2]
                                url_evento = base_url + url_evento

                            eventos.append({
                                "id": f"cultura-{len(eventos)}",
                                "titulo": titulo[:100] if len(titulo) > 100 else titulo,
                                "fecha": fecha,
                                "hora": "19:00",
                                "ubicacion": {
                                    "region": region,
                                    "comuna": comuna,
                                    "lugar": nombre
                                },
                                "tipo": tipo,
                                "descripcion": texto[:500],
                                "url": url_evento,
                                "imagen": "https://images.unsplash.com/photo-1518998053901-5348d3961a04?w=400"
                            })

                    except:
                        continue

                print(f"   ✅ {len([e for e in eventos if nombre in e['ubicacion']['lugar']])} eventos de {nombre}")
                time.sleep(1)

        except Exception as e:
            print(f"   ⚠️ Error {nombre}: {e}")

    print(f"   ✅ Total eventos museos: {len(eventos)}")
    return eventos


def scrape_keai():
    """Extrae eventos de Keai"""
    eventos = []
    print("\n🎪 Keai")

    url = "https://keai.cl/"

    try:
        print(f"   📍 Descargando: {url}")
        response = requests.get(url, headers=get_headers(), timeout=30)

        if response.status_code == 200:
            print("   ✅ Página descargada")
            soup = BeautifulSoup(response.text, 'html.parser')

            elementos = soup.find_all(['article', 'div'], class_=lambda x: x and any(k in str(x).lower()
                                    for k in ['evento', 'activity', 'experiencia']))

            for idx, elem in enumerate(elementos[:20]):
                try:
                    texto = elem.get_text(strip=True)

                    if len(texto) > 50 and len(texto) < 1000:
                        titulo_elem = elem.find(['h2', 'h3', 'h4'])
                        titulo = titulo_elem.get_text(strip=True) if titulo_elem else texto[:80] + "..."

                        region, comuna = detectar_region_comuna(texto)
                        if not region:
                            region = "Metropolitana"
                            comuna = "Santiago"

                        fecha = (datetime.now() + timedelta(days=5 + idx)).strftime("%Y-%m-%d")

                        tipo = "Experiencia"
                        if any(p in texto.lower() for p in ['taller', 'curso']):
                            tipo = "Taller"
                        elif any(p in texto.lower() for p in ['tour', 'visita']):
                            tipo = "Visita"

                        eventos.append({
                            "id": f"cultura-{len(eventos)}",
                            "titulo": titulo[:100] if len(titulo) > 100 else titulo,
                            "fecha": fecha,
                            "hora": "15:00",
                            "ubicacion": {
                                "region": region,
                                "comuna": comuna,
                                "lugar": "Santiago"
                            },
                            "tipo": tipo,
                            "descripcion": texto[:500],
                            "url": url,
                            "imagen": "https://images.unsplash.com/photo-1516280440614-6697288d5d38?w=400"
                        })

                except:
                    continue

            print(f"   ✅ {len(eventos)} eventos extraídos")
        else:
            print(f"   ❌ Error HTTP: {response.status_code}")

    except Exception as e:
        print(f"   ⚠️ Error: {e}")

    return eventos


def get_eventos_demo():
    """Retorna eventos culturales de demo para todas las regiones"""
    eventos = []

    # Eventos por región
    eventos_por_region = {
        "Metropolitana": [
            {"titulo": "Exposición Arte Contemporáneo", "tipo": "Exposición", "lugar": "Museo Nacional de Bellas Artes", "comuna": "Santiago"},
            {"titulo": "Festival de Jazz en Providencia", "tipo": "Música", "lugar": "Teatro Nescafé", "comuna": "Providencia"},
            {"titulo": "Obra de Teatro: El Círculo", "tipo": "Teatro", "lugar": "GAM Centro Cultural", "comuna": "Santiago"},
            {"titulo": "Ciclo de Cine Nacional", "tipo": "Cine", "lugar": "Cine Arte Alameda", "comuna": "Santiago"},
            {"titulo": "Concierto Sinfónico", "tipo": "Música", "lugar": "Teatro Municipal", "comuna": "Santiago"},
            {"titulo": "Taller de Cerámica", "tipo": "Taller", "lugar": "Centro Cultural La Moneda", "comuna": "Santiago"},
            {"titulo": "Exposición Fotográfica", "tipo": "Exposición", "lugar": "Museo de Arte Contemporáneo", "comuna": "Santiago"},
            {"titulo": "Feria del Libro", "tipo": "Exposición", "lugar": "Parque Forestal", "comuna": "Santiago"},
            {"titulo": "Ballet Nacional", "tipo": "Teatro", "lugar": "Teatro Municipal", "comuna": "Santiago"},
            {"titulo": "Festival de Música Clásica", "tipo": "Música", "lugar": "Iglesia de San Francisco", "comuna": "Santiago"},
        ],
        "Valparaíso": [
            {"titulo": "Festival de Cine de Valparaíso", "tipo": "Cine", "lugar": "Teatro Mayo", "comuna": "Valparaíso"},
            {"titulo": "Exposición de Arte Local", "tipo": "Exposición", "lugar": "Museo a Cielo Abierto", "comuna": "Valparaíso"},
            {"titulo": "Concierto de Orquesta", "tipo": "Música", "lugar": "Sede cultural Viña del Mar", "comuna": "Viña del Mar"},
        ],
        "Biobío": [
            {"titulo": "Teatro Universitario", "tipo": "Teatro", "lugar": "Teatro UdeC", "comuna": "Concepción"},
            {"titulo": "Feria de Arte Popular", "tipo": "Exposición", "lugar": "Casa del Arte", "comuna": "Concepción"},
        ],
        "Antofagasta": [
            {"titulo": "Festival de la Música del Desierto", "tipo": "Música", "lugar": "Teatro Municipal de Antofagasta", "comuna": "Antofagasta"},
            {"titulo": "Exposición Cultura Atacameña", "tipo": "Exposición", "lugar": "Museo Regional", "comuna": "Antofagasta"},
        ],
        "La Araucanía": [
            {"titulo": "Festival Mapuche", "tipo": "Exposición", "lugar": "Centro Cultural de Temuco", "comuna": "Temuco"},
            {"titulo": "Teatro Folclórico", "tipo": "Teatro", "lugar": "Teatro Municipal", "comuna": "Temuco"},
        ],
        "Los Lagos": [
            {"titulo": "Festival de la Iglesia de madera", "tipo": "Exposición", "lugar": "Castro", "comuna": "Castro"},
            {"titulo": "Concierto en la Costanera", "tipo": "Música", "lugar": "Puerto Montt", "comuna": "Puerto Montt"},
        ],
        "Araucanía": [
            {"titulo": "Semana de la Araucanía", "tipo": "Exposición", "lugar": "Parque Museo", "comuna": "Temuco"},
        ],
        "Coquimbo": [
            {"titulo": "Festival de la Serena", "tipo": "Música", "lugar": "Anfiteatro La Serena", "comuna": "La Serena"},
        ],
        "Atacama": [
            {"titulo": "Festival de la Cultura del Desierto", "tipo": "Exposición", "lugar": "Copiapó", "comuna": "Copiapó"},
        ],
        "Maule": [
            {"titulo": "Feria del Libro de Talca", "tipo": "Exposición", "lugar": "Talca", "comuna": "Talca"},
        ],
        "Los Ríos": [
            {"titulo": "Festival de la Costanera", "tipo": "Música", "lugar": "Valdivia", "comuna": "Valdivia"},
        ],
        "Ñuble": [
            {"titulo": "Exposición de Arte Chillán", "tipo": "Exposición", "lugar": "Chillán", "comuna": "Chillán"},
        ],
        "Aysén": [
            {"titulo": "Festival de la Patagonia", "tipo": "Exposición", "lugar": "Coyhaique", "comuna": "Coyhaique"},
        ],
        "Magallanes": [
            {"titulo": "Festival de Invierno", "tipo": "Música", "lugar": "Punta Arenas", "comuna": "Punta Arenas"},
        ],
        "Tarapacá": [
            {"titulo": "Festival de la Cultura del Norte", "tipo": "Exposición", "lugar": "Iquique", "comuna": "Iquique"},
        ],
        "Arica y Parinacota": [
            {"titulo": "Festival de la Cultura Andina", "tipo": "Exposición", "lugar": "Arica", "comuna": "Arica"},
        ],
    }

    fecha_base = datetime.now()

    # URLs de búsqueda de eventos culturales por región
    urls_busqueda = {
        "Metropolitana": "https://chilecultura.gob.cl/events/search/?region=metropolitana",
        "Valparaíso": "https://chilecultura.gob.cl/events/search/?region=valparaiso",
        "Biobío": "https://chilecultura.gob.cl/events/search/?region=biobio",
        "Antofagasta": "https://chilecultura.gob.cl/events/search/?region=antofagasta",
        "La Araucanía": "https://chilecultura.gob.cl/events/search/?region=araucania",
        "Los Lagos": "https://chilecultura.gob.cl/events/search/?region=los-lagos",
        "Araucanía": "https://chilecultura.gob.cl/events/search/?region=araucania",
        "Coquimbo": "https://chilecultura.gob.cl/events/search/?region=coquimbo",
        "Atacama": "https://chilecultura.gob.cl/events/search/?region=atacama",
        "Maule": "https://chilecultura.gob.cl/events/search/?region=maule",
        "Los Ríos": "https://chilecultura.gob.cl/events/search/?region=los-rios",
        "Ñuble": "https://chilecultura.gob.cl/events/search/?region=nuble",
        "Aysén": "https://chilecultura.gob.cl/events/search/?region=aysen",
        "Magallanes": "https://chilecultura.gob.cl/events/search/?region=magallanes",
        "Tarapacá": "https://chilecultura.gob.cl/events/search/?region=tarapaca",
        "Arica y Parinacota": "https://chilecultura.gob.cl/events/search/?region=arica-parinacota"
    }

    # Imágenes por tipo de evento (usando picsum.photos)
    imagenes_por_tipo = {
        "Exposición": [
            "https://picsum.photos/400/300?random=1",
            "https://picsum.photos/400/300?random=2",
            "https://picsum.photos/400/300?random=3"
        ],
        "Música": [
            "https://picsum.photos/400/300?random=10",
            "https://picsum.photos/400/300?random=11",
            "https://picsum.photos/400/300?random=12"
        ],
        "Teatro": [
            "https://picsum.photos/400/300?random=20",
            "https://picsum.photos/400/300?random=21",
            "https://picsum.photos/400/300?random=22"
        ],
        "Cine": [
            "https://picsum.photos/400/300?random=30",
            "https://picsum.photos/400/300?random=31",
            "https://picsum.photos/400/300?random=32"
        ],
        "Taller": [
            "https://picsum.photos/400/300?random=40",
            "https://picsum.photos/400/300?random=41"
        ],
        "Visita": [
            "https://picsum.photos/400/300?random=50",
            "https://picsum.photos/400/300?random=51"
        ],
        "Experiencia": [
            "https://picsum.photos/400/300?random=60",
            "https://picsum.photos/400/300?random=61"
        ]
    }

    for region, lista_eventos in eventos_por_region.items():
        for idx, evento in enumerate(lista_eventos):
            dias_fecha = (list(eventos_por_region.keys()).index(region) * 5) + idx
            fecha = (fecha_base + timedelta(days=dias_fecha)).strftime("%Y-%m-%d")

            hora = "19:00" if evento["tipo"] in ["Teatro", "Música"] else "10:00"

            # Generar URL de búsqueda en Google para el evento
            titulo_busqueda = evento["titulo"].replace(" ", "+")
            url_google = f"https://www.google.com/search?q={titulo_busqueda}+{evento['comuna'].replace(' ', '+')}+Chile"

            # Seleccionar imagen según tipo
            imagenes_tipo = imagenes_por_tipo.get(evento["tipo"], imagenes_por_tipo["Exposición"])
            imagen = imagenes_tipo[idx % len(imagenes_tipo)]

            eventos.append({
                "id": f"demo-{region.lower().replace(' ', '-')}-{idx}",
                "titulo": evento["titulo"],
                "fecha": fecha,
                "hora": hora,
                "ubicacion": {
                    "region": region,
                    "comuna": evento["comuna"],
                    "lugar": evento["lugar"]
                },
                "tipo": evento["tipo"],
                "descripcion": f"Evento cultural de {evento['tipo'].lower()} en {evento['lugar']}, {evento['comuna']}. No te pierdas esta actividad cultural única en la región de {region}.",
                "url": url_google,
                "imagen": imagen
            })

    return eventos


def scrape_cultura():
    """Función principal que scrapea todas las fuentes culturales"""
    print("=" * 60)
    print("🎭 Scraper de Eventos Culturales Chilenos")
    print("📦 Compatible con macOS Catalina (requests + BeautifulSoup)")
    print("=" * 60)

    todos_los_eventos = []

    # Intentar scrapeo real
    print("\n📡 Scrapeando fuentes culturales...")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    # Scrapear ChileCultura
    try:
        eventos = scrape_chilecultura()
        todos_los_eventos.extend(eventos)
        time.sleep(2)
    except Exception as e:
        print(f"   ❌ Error ChileCultura: {e}")

    # Si pocos eventos, agregar museos
    if len(todos_los_eventos) < 20:
        try:
            eventos = scrape_museos()
            todos_los_eventos.extend(eventos)
            time.sleep(2)
        except Exception as e:
            print(f"   ❌ Error Museos: {e}")

    # Si aún pocos, agregar Keai
    if len(todos_los_eventos) < 50:
        try:
            eventos = scrape_keai()
            todos_los_eventos.extend(eventos)
        except Exception as e:
            print(f"   ❌ Error Keai: {e}")

    print("\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    # Si no encontramos nada, usar datos de demo
    if len(todos_los_eventos) < 10:
        print("\n⚠️ Pocos eventos encontrados, agregando datos de demo...")
        todos_los_eventos = get_eventos_demo()

    # Filtrar eventos futuros (próximos 30 días)
    hoy = datetime.now()
    fecha_limite = hoy + timedelta(days=30)

    eventos_futuros = []
    for evento in todos_los_eventos:
        try:
            fecha_evento = datetime.fromisoformat(evento["fecha"])
            if hoy <= fecha_evento <= fecha_limite:
                eventos_futuros.append(evento)
        except:
            # Si no se puede parsear la fecha, incluir
            eventos_futuros.append(evento)

    # Limitar a 100 eventos máximo
    eventos_futuros = eventos_futuros[:100]

    # Guardar en JSON
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        json.dump({
            "fecha_actualizacion": datetime.now().isoformat(),
            "total": len(eventos_futuros),
            "eventos": eventos_futuros
        }, f, ensure_ascii=False, indent=2)

    # Mostrar resumen por región
    from collections import Counter
    regiones = [e['ubicacion']['region'] for e in eventos_futuros]
    conteo = Counter(regiones)

    print(f"\n✅ {len(eventos_futuros)} eventos guardados en {OUTPUT_FILE}")
    print("\n📊 Resumen por región:")
    for region, cantidad in conteo.most_common():
        print(f"   • {region}: {cantidad} eventos")

    print("\n" + "=" * 60)
    print("🎉 Scraping cultural completado")
    print("=" * 60)

    return len(eventos_futuros)


if __name__ == "__main__":
    total = scrape_cultura()
