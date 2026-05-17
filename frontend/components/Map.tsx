"use client";

/**
 * Map.tsx - Mapa principal de AireLibre
 *
 * Integración correcta MapLibre + deck.gl usando MapboxOverlay (patrón 2026).
 * Referencia: https://deck.gl/docs/developer-guide/base-maps/using-with-maplibre
 *
 * Ventajas de MapboxOverlay vs sincronización manual de Deck:
 * - Una sola cámara, una sola fuente de verdad.
 * - Compatible con controles de MapLibre (NavigationControl, Popup, etc).
 * - Modo `interleaved: true` permite que los hexágonos se rendericen ENTRE
 *   capas del basemap (debajo del texto, por ejemplo).
 *
 * Click en hexágono → actualiza store global (zustand).
 */

import { useEffect, useRef, useState } from "react";
import maplibregl from "maplibre-gl";
import "maplibre-gl/dist/maplibre-gl.css";
import { MapboxOverlay } from "@deck.gl/mapbox";
import { H3HexagonLayer } from "@deck.gl/geo-layers";
import { useHexagonStore } from "@/lib/store";
import { useZonas, useHexagonosDeZona } from "@/lib/api";

// ============================================================
// Constantes
// ============================================================

// Colores por categoría de riesgo (RGBA 0-255)
const COLORES_RIESGO: Record<string, [number, number, number, number]> = {
  bajo: [34, 197, 94, 160],
  moderado: [234, 179, 8, 180],
  alto: [249, 115, 22, 200],
  crítico: [220, 38, 38, 220],
  sin_datos: [156, 163, 175, 100],
};

const ESTILO_MAPA =
  process.env.NEXT_PUBLIC_MAPLIBRE_STYLE ||
  "https://basemaps.cartocdn.com/gl/positron-gl-style/style.json";

const VISTA_INICIAL = {
  longitude: -99.0,
  latitude: 22.0,
  zoom: 4.5,
};

// ============================================================
// Tipos
// ============================================================

interface HexagonFeature {
  properties: {
    h3_index: string;
    indice_total: number | null;
    categoria: string | null;
  };
}

// ============================================================
// Componente
// ============================================================

export default function Map() {
  const containerRef = useRef<HTMLDivElement>(null);
  const mapRef = useRef<maplibregl.Map | null>(null);
  const overlayRef = useRef<MapboxOverlay | null>(null);
  const [mapaLoaded, setMapaLoaded] = useState(false);

  const zonaActiva = useHexagonStore((s) => s.zonaActiva);
  const setZonaActiva = useHexagonStore((s) => s.setZonaActiva);
  const setHexagonoSeleccionado = useHexagonStore((s) => s.setHexagonoSeleccionado);

  const { data: zonas } = useZonas();
  const { data: hexagonos } = useHexagonosDeZona(zonaActiva);

  // ----- Inicializar MapLibre + MapboxOverlay -----
  useEffect(() => {
    if (!containerRef.current || mapRef.current) return;

    const map = new maplibregl.Map({
      container: containerRef.current,
      style: ESTILO_MAPA,
      center: [VISTA_INICIAL.longitude, VISTA_INICIAL.latitude],
      zoom: VISTA_INICIAL.zoom,
      attributionControl: { compact: true },
    });

    map.addControl(new maplibregl.NavigationControl(), "top-right");

    map.on("load", () => {
      // MapboxOverlay con modo overlaid (más simple y compatible).
      // Si quieres interleaving (hexágonos debajo de texto), pasar interleaved: true
      // y especificar `beforeId` en cada layer.
      const overlay = new MapboxOverlay({
        interleaved: false,
        layers: [],
      });
      map.addControl(overlay as unknown as maplibregl.IControl);
      overlayRef.current = overlay;
      setMapaLoaded(true);
    });

    mapRef.current = map;

    return () => {
      map.remove();
      mapRef.current = null;
      overlayRef.current = null;
      setMapaLoaded(false);
    };
  }, []);

  // ----- Fly to cuando cambia zona -----
  useEffect(() => {
    if (!mapRef.current || !zonas || !zonaActiva) return;
    const zona = zonas.features.find((f) => f.id === zonaActiva);
    if (zona) {
      mapRef.current.flyTo({
        center: [zona.properties.centro_lon, zona.properties.centro_lat],
        zoom: 11,
        duration: 1500,
      });
    }
  }, [zonaActiva, zonas]);

  // ----- Actualizar layers cuando llegan los hexágonos -----
  useEffect(() => {
    if (!overlayRef.current || !mapaLoaded) return;

    const layers = hexagonos
      ? [
          new H3HexagonLayer<HexagonFeature>({
            id: "hexagonos-riesgo",
            data: hexagonos.features,
            pickable: true,
            wireframe: false,
            filled: true,
            extruded: false,
            highPrecision: "auto",
            getHexagon: (d) => d.properties.h3_index,
            getFillColor: (d) => {
              const cat = d.properties.categoria || "sin_datos";
              return COLORES_RIESGO[cat] || COLORES_RIESGO.sin_datos;
            },
            getLineColor: [255, 255, 255, 80],
            lineWidthMinPixels: 1,
            onClick: (info) => {
              if (info.object) {
                setHexagonoSeleccionado(info.object.properties.h3_index);
              }
            },
          }),
        ]
      : [];

    overlayRef.current.setProps({ layers });
  }, [hexagonos, mapaLoaded, setHexagonoSeleccionado]);

  return (
    <div className="relative w-full h-full">
      <div ref={containerRef} className="absolute inset-0" />

      {/* Selector de zona flotante */}
      <div className="absolute top-4 left-4 z-10">
        <select
          value={zonaActiva || ""}
          onChange={(e) => setZonaActiva(e.target.value || null)}
          className="bg-white/95 backdrop-blur shadow-lg rounded-lg px-4 py-2 text-sm font-medium border border-gray-200"
        >
          <option value="">— Selecciona zona —</option>
          {zonas?.features.map((z) => (
            <option key={z.id} value={z.id as string}>
              {z.properties.nombre}, {z.properties.estado}
            </option>
          ))}
        </select>
      </div>

      {/* Leyenda flotante */}
      <div className="absolute bottom-6 left-4 z-10 bg-white/95 backdrop-blur shadow-lg rounded-lg p-3 text-xs">
        <div className="font-semibold mb-2 text-gray-700">Nivel de riesgo</div>
        <div className="space-y-1">
          {(["bajo", "moderado", "alto", "crítico"] as const).map((cat) => (
            <div key={cat} className="flex items-center gap-2">
              <div
                className="w-4 h-4 rounded"
                style={{
                  backgroundColor: `rgb(${COLORES_RIESGO[cat][0]}, ${COLORES_RIESGO[cat][1]}, ${COLORES_RIESGO[cat][2]})`,
                }}
              />
              <span className="capitalize text-gray-600">{cat}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
