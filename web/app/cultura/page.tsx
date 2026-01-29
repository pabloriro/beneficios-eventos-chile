"use client";

import { useEffect, useState } from "react";
import Link from "next/link";

// Tipo para los eventos culturales
type Ubicacion = {
  region: string;
  comuna: string;
  lugar: string;
};

type EventoCultural = {
  id: string;
  titulo: string;
  fecha: string;
  hora: string;
  ubicacion: Ubicacion;
  tipo: string;
  descripcion: string;
  url: string;
  imagen: string;
};

type CulturaData = {
  fecha_actualizacion: string;
  total: number;
  eventos: EventoCultural[];
};

// Lista de regiones y comunas de Chile
const REGIONES_CHILE = [
  {
    region: "Arica y Parinacota",
    comunas: ["Arica", "Camarones", "Putre"]
  },
  {
    region: "Tarapacá",
    comunas: ["Iquique", "Alto Hospicio", "Pozo Almonte", "Camiña", "Colchane", "Huara", "Pica"]
  },
  {
    region: "Antofagasta",
    comunas: ["Antofagasta", "Mejillones", "Sierra Gorda", "Taltal", "Calama", "Ollagüe", "San Pedro de Atacama"]
  },
  {
    region: "Atacama",
    comunas: ["Copiapó", "Caldera", "Tierra Amarilla", "Chañaral", "Diego de Almagro", "Vallenar", "Alto del Carmen"]
  },
  {
    region: "Coquimbo",
    comunas: ["La Serena", "Coquimbo", "Andacollo", "La Higuera", "Paihuano", "Vicuña", "Illapel", "Canela", "Los Vilos", "Salamanca", "Ovalle", "Combarbalá", "Monte Patria", "Punitaqui", "Río Hurtado"]
  },
  {
    region: "Valparaíso",
    comunas: ["Valparaíso", "Casablanca", "Concón", "Juan Fernández", "Puchuncaví", "Quintero", "Viña del Mar", "Isla de Pascua", "Los Andes", "Calle Larga", "Rinconada", "San Esteban", "La Ligua", "Cabildo", "Papudo", "Petorca", "Zapallar", "Quillota", "Calera", "Hijuelas", "La Cruz", "Nogales", "San Antonio", "Algarrobo", "Cartagena", "El Quisco", "El Tabo", "Santo Domingo", "San Felipe", "Catemu", "Llaillay", "Panquehue", "Putaendo", "Santa María", "Quillota", "Olmué", "Limache"]
  },
  {
    region: "Metropolitana",
    comunas: ["Cerrillos", "Cerro Navia", "Conchalí", "El Bosque", "Estación Central", "Huechuraba", "Independencia", "La Cisterna", "La Florida", "La Granja", "La Pintana", "La Reina", "Las Condes", "Lo Barnechea", "Lo Espejo", "Lo Prado", "Macul", "Maipú", "Ñuñoa", "Pedro Aguirre Cerda", "Peñalolén", "Providencia", "Pudahuel", "Quilicura", "Quinta Normal", "Recoleta", "Renca", "San Joaquín", "San Miguel", "San Ramón", "Santiago", "Vitacura", "Colina", "Lampa", "Til Til", "Puente Alto", "Pirque", "San José de Maipo"]
  },
  {
    region: "Libertador General Bernardo O'Higgins",
    comunas: ["Rancagua", "Codegua", "Coinco", "Coltauco", "Doñihue", "Graneros", "Las Cabras", "Machalí", "Malloa", "Mostazal", "Olivar", "Peumo", "Pichidegua", "Quinta de Tilcoco", "Rengo", "Requínoa", "San Vicente", "San Fernando", "Chépica", "Chimbarongo", "Lolol", "Nancagua", "Palmilla", "Peralillo", "Placilla", "Pumanque", "Santa Cruz"]
  },
  {
    region: "Maule",
    comunas: ["Talca", "Constitución", "Curepto", "Empedrado", "Maule", "Pelarco", "Pencahue", "Río Claro", "San Clemente", "San Rafael", "Cauquenes", "Chanco", "Pelluhue", "Curicó", "Hualañé", "Licantén", "Molina", "Rauco", "Romeral", "Sagrada Familia", "Teno", "Vichuquén", "Linares", "Colbún", "Longaví", "Parral", "Retiro", "San Javier", "Villa Alegre", "Yerbas Buenas"]
  },
  {
    region: "Ñuble",
    comunas: ["Cobquecura", "Coelemu", "Ninhue", "Portezuelo", "Quirihue", "Treguaco", "Coihueco", "Chillán", "Chillán Viejo", "Bulnes", "Cobquecura", "Coelemu", "El Carmen", "Ninhue", "Ñiquén", "Pemuco", "Pinto", "Portezuelo", "Quillón", "Quirihue", "Ránquil", "San Carlos", "San Fabián", "San Ignacio", "San Nicolás", "Treguaco", "Yungay"]
  },
  {
    region: "Biobío",
    comunas: ["Concepción", "Coronel", "Chiguayante", "Florida", "Hualpén", "Hualqui", "Lota", "Penco", "San Pedro de la Paz", "Santa Juana", "Talcahuano", "Tomé", "Hualqui", "Lebu", "Arauco", "Cañete", "Contulmo", "Curanilahue", "Los Álamos", "Tirúa", "Los Ángeles", "Antuco", "Cabrero", "Laja", "Mulchén", "Nacimiento", "Negrete", "Quilleco", "San Rosendo", "Santa Bárbara", "Tucapel", "Yumbel", "Alto Biobío"]
  },
  {
    region: "La Araucanía",
    comunas: ["Temuco", "Carahue", "Cholchol", "Cunco", "Curarrehue", "Freire", "Galvarino", "Gorbea", "Lautaro", "Loncoche", "Melipeuco", "Nueva Imperial", "Padre Las Casas", "Perquenco", "Pitrufquén", "Pucón", "Saavedra", "Teodoro Schmidt", "Toltén", "Vilcún", "Villarrica", "Angol", "Collipulli", "Curacautín", "Ercilla", "Lonquimay", "Los Sauces", "Lumaco", "Purén", "Renaico", "Traiguén", "Victoria"]
  },
  {
    region: "Los Ríos",
    comunas: ["Valdivia", "Corral", "Lanco", "Los Lagos", "Máfil", "Mariquina", "Paillaco", "Panguipulli", "La Unión", "Futrono", "Lago Ranco", "Río Bueno"]
  },
  {
    region: "Los Lagos",
    comunas: ["Puerto Montt", "Calbuco", "Cochamó", "Fresia", "Frutillar", "LLanquihue", "Los Muermos", "Maullín", "Puerto Varas", "Castro", "Ancud", "Chonchi", "Curaco de Vélez", "Dalcahue", "Puqueldón", "Queilén", "Quellón", "Quemchi", "Osorno", "Puerto Octay", "Purranque", "Puyehue", "Río Negro", "San Juan de la Costa", "San Pablo", "Chaitén", "Futaleufú", "Hualaihué", "Palena"]
  },
  {
    region: "Aysén del General Carlos Ibáñez del Campo",
    comunas: ["Coyhaique", "Lago Verde", "Aysén", "Cisnes", "Guaitecas", "Chile Chico", "Río Ibáñez", "Cochrane", "O'Higgins", "Tortel"]
  },
  {
    region: "Magallanes y de la Antártica Chilena",
    comunas: ["Punta Arenas", "Laguna Blanca", "Río Verde", "San Gregorio", "Cabo de Hornos", "Antártica", "Porvenir", "Primavera", "Timaukel", "Natales", "Torres del Paine"]
  }
];

// Colores por tipo de evento
const tipoColores: Record<string, string> = {
  "Exposición": "bg-purple-100 text-purple-800",
  "Música": "bg-pink-100 text-pink-800",
  "Teatro": "bg-blue-100 text-blue-800",
  "Cine": "bg-orange-100 text-orange-800",
  "Taller": "bg-green-100 text-green-800",
  "Visita": "bg-teal-100 text-teal-800",
  "Experiencia": "bg-indigo-100 text-indigo-800"
};

async function getCultura(): Promise<CulturaData> {
  const response = await fetch("/cultura.json");
  const data = await response.json();
  return data;
}

export default function CulturaPage() {
  const [data, setData] = useState<CulturaData | null>(null);
  const [loading, setLoading] = useState(true);
  const [selectedRegion, setSelectedRegion] = useState<string | null>(null);
  const [selectedComuna, setSelectedComuna] = useState<string | null>(null);
  const [filtroTipo, setFiltroTipo] = useState<string | null>(null);
  const [filtroFecha, setFiltroFecha] = useState<string | null>(null);

  // Comunas disponibles según región seleccionada
  const comunasDisponibles = selectedRegion
    ? REGIONES_CHILE.find(r => r.region === selectedRegion)?.comunas || []
    : [];

  useEffect(() => {
    async function loadData() {
      try {
        const cultura = await getCultura();
        setData(cultura);
      } catch (error) {
        console.error("Error cargando cultura:", error);
      } finally {
        setLoading(false);
      }
    }
    loadData();
  }, []);

  // Filtrar eventos
  const eventosFiltrados = data?.eventos.filter(evento => {
    // Filtro por región
    if (selectedRegion && evento.ubicacion.region !== selectedRegion) {
      return false;
    }
    // Filtro por comuna
    if (selectedComuna && evento.ubicacion.comuna !== selectedComuna) {
      return false;
    }
    // Filtro por tipo
    if (filtroTipo && evento.tipo !== filtroTipo) {
      return false;
    }
    // Filtro por fecha
    if (filtroFecha) {
      const fechaEvento = new Date(evento.fecha);
      const hoy = new Date();
      hoy.setHours(0, 0, 0, 0);

      if (filtroFecha === "hoy") {
        const fechaEventoStr = fechaEvento.toISOString().split('T')[0];
        const hoyStr = hoy.toISOString().split('T')[0];
        return fechaEventoStr === hoyStr;
      } else if (filtroFecha === "semana") {
        const semana = new Date(hoy);
        semana.setDate(semana.getDate() + 7);
        return fechaEvento >= hoy && fechaEvento <= semana;
      } else if (filtroFecha === "mes") {
        const mes = new Date(hoy);
        mes.setDate(mes.getDate() + 30);
        return fechaEvento >= hoy && fechaEvento <= mes;
      }
    }
    return true;
  }) || [];

  // Obtener tipos únicos
  const tipos = data ? Array.from(new Set(data.eventos.map((e) => e.tipo))) : [];

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-purple-50 to-pink-100 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-purple-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Cargando eventos culturales...</p>
        </div>
      </div>
    );
  }

  if (!data) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-purple-50 to-pink-100 flex items-center justify-center">
        <div className="bg-white rounded-lg shadow p-8">
          <p className="text-gray-500">Error al cargar eventos culturales</p>
          <Link href="/" className="mt-4 inline-block text-purple-600 hover:text-purple-800">
            Volver al inicio
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-50 to-pink-100">
      {/* Header */}
      <header className="bg-white shadow-md">
        <div className="max-w-7xl mx-auto px-4 py-6 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-gray-900">
                Eventos Culturales Chilenos
              </h1>
              <p className="mt-2 text-gray-600">
                Descubre eventos culturales en tu región
              </p>
            </div>
            <Link
              href="/"
              className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md text-white bg-blue-600 hover:bg-blue-700"
            >
              Beneficios Bancarios
            </Link>
          </div>
        </div>
      </header>

      {/* Main content */}
      <main className="max-w-7xl mx-auto px-4 py-8 sm:px-6 lg:px-8">
        {/* Stats */}
        <div className="mb-8 bg-white rounded-lg shadow p-6">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="text-center">
              <p className="text-4xl font-bold text-purple-600">{eventosFiltrados.length}</p>
              <p className="text-gray-600">
                {selectedRegion || selectedComuna ? "Eventos filtrados" : "Eventos totales"}
              </p>
            </div>
            <div className="text-center">
              <p className="text-sm text-gray-500">
                Actualizado: {new Date(data.fecha_actualizacion).toLocaleString("es-CL")}
              </p>
            </div>
            <div className="text-center">
              <span className="inline-flex items-center px-3 py-1 rounded-full text-sm font-medium bg-purple-100 text-purple-800">
                Próximos 30 días
              </span>
            </div>
          </div>
        </div>

        {/* Selectores de ubicación */}
        <div className="mb-6 bg-white rounded-lg shadow p-6">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">Selecciona tu ubicación</h2>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {/* Selector de región */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Región
              </label>
              <select
                value={selectedRegion || ""}
                onChange={(e) => {
                  setSelectedRegion(e.target.value || null);
                  setSelectedComuna(null);
                }}
                className="block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-purple-500 focus:border-purple-500"
              >
                <option value="">Todas las regiones</option>
                {REGIONES_CHILE.map((r) => (
                  <option key={r.region} value={r.region}>
                    {r.region}
                  </option>
                ))}
              </select>
            </div>

            {/* Selector de comuna */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Comuna
              </label>
              <select
                value={selectedComuna || ""}
                onChange={(e) => setSelectedComuna(e.target.value || null)}
                disabled={!selectedRegion}
                className="block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-purple-500 focus:border-purple-500 disabled:bg-gray-100 disabled:cursor-not-allowed"
              >
                <option value="">Todas las comunas</option>
                {comunasDisponibles.map((comuna) => (
                  <option key={comuna} value={comuna}>
                    {comuna}
                  </option>
                ))}
              </select>
            </div>
          </div>

          {/* Mostrar ubicación seleccionada */}
          {(selectedRegion || selectedComuna) && (
            <div className="mt-4 flex items-center justify-between bg-purple-50 rounded-lg p-3">
              <div className="text-sm text-gray-700">
                <span className="font-medium">Ubicación:</span>
                {selectedRegion && <span className="ml-1">{selectedRegion}</span>}
                {selectedComuna && <span className="ml-1">› {selectedComuna}</span>}
              </div>
              <button
                onClick={() => {
                  setSelectedRegion(null);
                  setSelectedComuna(null);
                }}
                className="text-sm text-purple-600 hover:text-purple-800 font-medium"
              >
                Limpiar filtros
              </button>
            </div>
          )}
        </div>

        {/* Filtros adicionales */}
        {(tipos.length > 0 || selectedRegion) && (
          <div className="mb-6 flex flex-wrap gap-4 bg-white rounded-lg shadow p-4">
            {/* Filtro por tipo */}
            {tipos.length > 0 && (
              <div className="flex flex-wrap gap-2 items-center">
                <span className="text-sm font-medium text-gray-700 mr-2">
                  Tipo:
                </span>
                <button
                  onClick={() => setFiltroTipo(null)}
                  className={`px-3 py-1 rounded-full text-xs font-medium transition-all ${
                    filtroTipo === null
                      ? "bg-gray-800 text-white"
                      : "bg-gray-100 text-gray-800 hover:bg-gray-200"
                  }`}
                >
                  Todos
                </button>
                {tipos.map((tipo) => (
                  <button
                    key={tipo}
                    onClick={() => setFiltroTipo(filtroTipo === tipo ? null : tipo)}
                    className={`px-3 py-1 rounded-full text-xs font-medium transition-all ${
                      filtroTipo === tipo
                        ? `${tipoColores[tipo] || "bg-gray-800 text-white"} ring-2 ring-offset-2 ring-purple-400`
                        : `${tipoColores[tipo] || "bg-gray-100 text-gray-800"} hover:opacity-80`
                    }`}
                  >
                    {tipo}
                  </button>
                ))}
              </div>
            )}

            {/* Filtro por fecha */}
            <div className="flex flex-wrap gap-2 items-center">
              <span className="text-sm font-medium text-gray-700 mr-2">
                Fecha:
              </span>
              <button
                onClick={() => setFiltroFecha(null)}
                className={`px-3 py-1 rounded-full text-xs font-medium transition-all ${
                  filtroFecha === null
                    ? "bg-gray-800 text-white"
                    : "bg-gray-100 text-gray-800 hover:bg-gray-200"
                }`}
              >
                Todos
              </button>
              <button
                onClick={() => setFiltroFecha(filtroFecha === "hoy" ? null : "hoy")}
                className={`px-3 py-1 rounded-full text-xs font-medium transition-all ${
                  filtroFecha === "hoy"
                    ? "bg-blue-600 text-white"
                    : "bg-blue-100 text-blue-800 hover:bg-blue-200"
                }`}
              >
                Hoy
              </button>
              <button
                onClick={() => setFiltroFecha(filtroFecha === "semana" ? null : "semana")}
                className={`px-3 py-1 rounded-full text-xs font-medium transition-all ${
                  filtroFecha === "semana"
                    ? "bg-green-600 text-white"
                    : "bg-green-100 text-green-800 hover:bg-green-200"
                }`}
              >
                Esta semana
              </button>
              <button
                onClick={() => setFiltroFecha(filtroFecha === "mes" ? null : "mes")}
                className={`px-3 py-1 rounded-full text-xs font-medium transition-all ${
                  filtroFecha === "mes"
                    ? "bg-orange-600 text-white"
                    : "bg-orange-100 text-orange-800 hover:bg-orange-200"
                }`}
              >
                Este mes
              </button>
            </div>
          </div>
        )}

        {/* Eventos grid */}
        {eventosFiltrados.length > 0 ? (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {eventosFiltrados.map((evento) => (
              <div
                key={evento.id}
                className="bg-white rounded-lg shadow-md hover:shadow-xl transition-all duration-300 overflow-hidden"
              >
                {/* Imagen */}
                <div className="h-48 bg-gradient-to-br from-purple-400 to-pink-400 relative">
                  {evento.imagen && evento.imagen !== "#" && (
                    <img
                      src={evento.imagen}
                      alt={evento.titulo}
                      className="w-full h-full object-cover"
                    />
                  )}
                  <div className="absolute top-3 right-3">
                    <span
                      className={`inline-flex items-center px-2 py-1 rounded-full text-xs font-medium ${
                        tipoColores[evento.tipo] || "bg-gray-100 text-gray-800"
                      }`}
                    >
                      {evento.tipo}
                    </span>
                  </div>
                </div>

                <div className="p-5">
                  {/* Fecha y hora */}
                  <div className="flex items-center text-sm text-gray-600 mb-2">
                    <svg
                      className="w-4 h-4 mr-1"
                      fill="none"
                      stroke="currentColor"
                      viewBox="0 0 24 24"
                    >
                      <path
                        strokeLinecap="round"
                        strokeLinejoin="round"
                        strokeWidth={2}
                        d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"
                      />
                    </svg>
                    {new Date(evento.fecha).toLocaleDateString("es-CL", {
                      weekday: "short",
                      year: "numeric",
                      month: "short",
                      day: "numeric",
                    })}{" "}
                    {evento.hora}
                  </div>

                  {/* Título */}
                  <h3 className="text-lg font-semibold text-gray-900 mb-2">
                    {evento.titulo}
                  </h3>

                  {/* Ubicación */}
                  <div className="flex items-start text-sm text-gray-600 mb-3">
                    <svg
                      className="w-4 h-4 mr-1 mt-0.5 flex-shrink-0"
                      fill="none"
                      stroke="currentColor"
                      viewBox="0 0 24 24"
                    >
                      <path
                        strokeLinecap="round"
                        strokeLinejoin="round"
                        strokeWidth={2}
                        d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z"
                      />
                      <path
                        strokeLinecap="round"
                        strokeLinejoin="round"
                        strokeWidth={2}
                        d="M15 11a3 3 0 11-6 0 3 3 0 016 0z"
                      />
                    </svg>
                    <span>
                      {evento.ubicacion.lugar}
                      <br />
                      {evento.ubicacion.comuna}, {evento.ubicacion.region}
                    </span>
                  </div>

                  {/* Descripción */}
                  <p className="text-gray-600 text-sm mb-4 line-clamp-2">
                    {evento.descripcion}
                  </p>

                  {/* Link */}
                  {evento.url && evento.url !== "#" && (
                    <a
                      href={evento.url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center text-purple-600 hover:text-purple-800 text-sm font-medium"
                    >
                      Ver evento →
                    </a>
                  )}
                </div>
              </div>
            ))}
          </div>
        ) : (
          <div className="text-center py-12">
            <div className="bg-white rounded-lg shadow p-8">
              <p className="text-gray-500 mb-4">
                No hay eventos disponibles para esta selección.
              </p>
              {(selectedRegion || selectedComuna || filtroTipo || filtroFecha) && (
                <button
                  onClick={() => {
                    setSelectedRegion(null);
                    setSelectedComuna(null);
                    setFiltroTipo(null);
                    setFiltroFecha(null);
                  }}
                  className="text-purple-600 hover:text-purple-800 font-medium"
                >
                  Limpiar todos los filtros
                </button>
              )}
            </div>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="bg-white border-t mt-12">
        <div className="max-w-7xl mx-auto px-4 py-6 sm:px-6 lg:px-8 text-center text-gray-500 text-sm">
          <p className="font-medium text-purple-600">
            Eventos culturales de Chile - Próximos 30 días
          </p>
          <p className="mt-2">
            Datos actualizados el {new Date(data.fecha_actualizacion).toLocaleDateString("es-CL")}
          </p>
        </div>
      </footer>
    </div>
  );
}
