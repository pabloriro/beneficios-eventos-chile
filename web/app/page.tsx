"use client";

import { useEffect, useState } from "react";
import { readFile } from "fs/promises";
import path from "path";
import Link from "next/link";

// Tipo para los beneficios
type Beneficio = {
  id: string;
  banco: string;
  titulo: string;
  descripcion: string;
  categoria: string;
  url: string;
  fecha_extraccion: string;
};

type BeneficiosData = {
  fecha_actualizacion: string;
  total: number;
  beneficios: Beneficio[];
};

// Colores por banco
const bancoColors: Record<string, string> = {
  "Banco de Chile": "bg-blue-100 text-blue-800",
  "Santander": "bg-red-100 text-red-800",
  "BCI": "bg-yellow-100 text-yellow-800",
  "Banco Estado": "bg-green-100 text-green-800",
};

const bancoBorderColors: Record<string, string> = {
  "Banco de Chile": "border-blue-500",
  "Santander": "border-red-500",
  "BCI": "border-yellow-500",
  "Banco Estado": "border-green-500",
};

async function getBeneficios(): Promise<BeneficiosData> {
  const response = await fetch("/beneficios.json");
  const data = await response.json();
  return data;
}

export default function Home() {
  const [data, setData] = useState<BeneficiosData | null>(null);
  const [filtroBanco, setFiltroBanco] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadData() {
      try {
        const beneficios = await getBeneficios();
        setData(beneficios);
      } catch (error) {
        console.error("Error cargando beneficios:", error);
      } finally {
        setLoading(false);
      }
    }
    loadData();
  }, []);

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Cargando beneficios...</p>
        </div>
      </div>
    );
  }

  if (!data) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center">
        <div className="bg-white rounded-lg shadow p-8">
          <p className="text-gray-500">Error al cargar beneficios</p>
        </div>
      </div>
    );
  }

  // Obtener bancos únicos
  const bancos = Array.from(new Set(data.beneficios.map((b) => b.banco)));

  // Filtrar beneficios
  const beneficiosFiltrados = filtroBanco
    ? data.beneficios.filter((b) => b.banco === filtroBanco)
    : data.beneficios;

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {/* Header */}
      <header className="bg-white shadow-md">
        <div className="max-w-7xl mx-auto px-4 py-6 sm:px-6 lg:px-8">
          <h1 className="text-3xl font-bold text-gray-900">
            Beneficiate
          </h1>
          <p className="mt-2 text-gray-600">
            Beneficios bancarios y eventos culturales en Chile
          </p>

          {/* Navigation cards */}
          <div className="mt-6 grid grid-cols-1 md:grid-cols-2 gap-4">
            <Link
              href="/"
              className="relative bg-gradient-to-br from-blue-500 to-indigo-600 rounded-lg p-6 text-white hover:from-blue-600 hover:to-indigo-700 transition-all shadow-md hover:shadow-xl"
            >
              <div className="flex items-center justify-between">
                <div>
                  <h2 className="text-xl font-bold mb-1">Beneficios Bancarios</h2>
                  <p className="text-blue-100 text-sm">Descubre los beneficios de tu banco</p>
                </div>
                <svg className="w-10 h-10 text-blue-200" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 10h18M7 15h1m4 0h1m-7 4h12a3 3 0 003-3V8a3 3 0 00-3-3H6a3 3 0 00-3 3v8a3 3 0 003 3z" />
                </svg>
              </div>
            </Link>

            <Link
              href="/cultura"
              className="relative bg-gradient-to-br from-purple-500 to-pink-600 rounded-lg p-6 text-white hover:from-purple-600 hover:to-pink-700 transition-all shadow-md hover:shadow-xl"
            >
              <div className="flex items-center justify-between">
                <div>
                  <h2 className="text-xl font-bold mb-1">Eventos Culturales</h2>
                  <p className="text-purple-100 text-sm">Encuentra eventos cerca de ti</p>
                </div>
                <svg className="w-10 h-10 text-purple-200" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M7 4V2a1 1 0 011-1h8a1 1 0 011 1v2m0 0h4a1 1 0 011 1v3a1 1 0 01-1 1h-1m-13 0H6a1 1 0 01-1-1V5a1 1 0 011-1h4m6 10a3 3 0 11-6 0 3 3 0 016 0z" />
                </svg>
              </div>
            </Link>
          </div>
        </div>
      </header>

      {/* Main content */}
      <main className="max-w-7xl mx-auto px-4 py-8 sm:px-6 lg:px-8">
        {/* Stats */}
        <div className="mb-8 bg-white rounded-lg shadow p-6">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="text-center">
              <p className="text-4xl font-bold text-blue-600">{beneficiosFiltrados.length}</p>
              <p className="text-gray-600">
                {filtroBanco ? `Beneficios ${filtroBanco}` : "Beneficios totales"}
              </p>
            </div>
            <div className="text-center">
              <p className="text-4xl font-bold text-green-600">{bancos.length}</p>
              <p className="text-gray-600">Bancos</p>
            </div>
            <div className="text-center">
              <p className="text-sm text-gray-500">
                Actualizado: {new Date(data.fecha_actualizacion).toLocaleString("es-CL")}
              </p>
            </div>
            <div className="text-center">
              <span className="inline-flex items-center px-3 py-1 rounded-full text-sm font-medium bg-yellow-100 text-yellow-800">
                Datos de demostración
              </span>
            </div>
          </div>
        </div>

        {/* Filtro por banco */}
        {bancos.length > 0 && (
          <div className="mb-6 flex flex-wrap gap-2 items-center bg-white rounded-lg shadow p-4">
            <span className="text-sm font-medium text-gray-700 mr-2">
              Filtrar por banco:
            </span>
            <button
              onClick={() => setFiltroBanco(null)}
              className={`px-4 py-2 rounded-full text-sm font-medium transition-all ${
                filtroBanco === null
                  ? "bg-gray-800 text-white ring-2 ring-gray-400"
                  : "bg-gray-100 text-gray-800 hover:bg-gray-200"
              }`}
            >
              Todos
            </button>
            {bancos.map((banco) => (
              <button
                key={banco}
                onClick={() => setFiltroBanco(filtroBanco === banco ? null : banco)}
                className={`px-4 py-2 rounded-full text-sm font-medium transition-all ${
                  filtroBanco === banco
                    ? `${bancoColors[banco]} ring-2 ring-offset-2 ring-gray-400`
                    : `${bancoColors[banco]} hover:opacity-80`
                }`}
              >
                {banco}
              </button>
            ))}
          </div>
        )}

        {/* Beneficios grid */}
        {beneficiosFiltrados.length > 0 ? (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {beneficiosFiltrados.map((beneficio) => (
              <div
                key={beneficio.id}
                className={`bg-white rounded-lg shadow-md hover:shadow-xl transition-all duration-300 overflow-hidden border-t-4 ${
                  bancoBorderColors[beneficio.banco] || "border-gray-500"
                }`}
              >
                <div className="p-6">
                  <div className="flex items-center justify-between mb-4">
                    <span
                      className={`inline-flex items-center px-3 py-1 rounded-full text-xs font-medium ${
                        bancoColors[beneficio.banco] || "bg-gray-100 text-gray-800"
                      }`}
                    >
                      {beneficio.banco}
                    </span>
                    <span className="inline-flex items-center px-2 py-1 rounded-full text-xs font-medium bg-purple-100 text-purple-800">
                      {beneficio.categoria}
                    </span>
                  </div>

                  <h3 className="text-lg font-semibold text-gray-900 mb-2">
                    {beneficio.titulo}
                  </h3>

                  <p className="text-gray-600 text-sm mb-4 line-clamp-3">
                    {beneficio.descripcion}
                  </p>

                  <a
                    href={beneficio.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center text-blue-600 hover:text-blue-800 text-sm font-medium"
                  >
                    Ver beneficio →
                  </a>
                </div>
              </div>
            ))}
          </div>
        ) : (
          <div className="text-center py-12">
            <div className="bg-white rounded-lg shadow p-8">
              <p className="text-gray-500 mb-4">
                No hay beneficios disponibles para este filtro.
              </p>
            </div>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="bg-white border-t mt-12">
        <div className="max-w-7xl mx-auto px-4 py-6 sm:px-6 lg:px-8 text-center text-gray-500 text-sm">
          <p className="font-medium text-yellow-600">
            ⚠️ Datos de demostración - Los beneficios mostrados son ejemplos ilustrativos
          </p>
          <p className="mt-2">
            Para obtener beneficios reales, visita directamente los sitios web de los bancos
          </p>
        </div>
      </footer>
    </div>
  );
}
