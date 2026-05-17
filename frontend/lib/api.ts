/**
 * lib/api.ts - Cliente del backend con TanStack Query
 */

import { useQuery, useMutation } from "@tanstack/react-query";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

// ============================================================
// Tipos
// ============================================================

export interface Zona {
  id: string;
  nombre: string;
  estado: string;
  pais: string;
  descripcion: string;
  centro_lat: number;
  centro_lon: number;
}

export interface ZonasResponse {
  type: "FeatureCollection";
  features: Array<{
    type: "Feature";
    id: string;
    geometry: GeoJSON.Polygon;
    properties: Zona;
  }>;
}

export interface HexagonoProperties {
  h3_index: string;
  centro_lat: number;
  centro_lon: number;
  indice_total: number | null;
  categoria: "bajo" | "moderado" | "alto" | "crítico" | null;
  componente_carga: number | null;
  componente_tendencia: number | null;
  componente_vulnerabilidad: number | null;
  componente_presion: number | null;
}

export interface HexagonosResponse {
  type: "FeatureCollection";
  features: Array<{
    type: "Feature";
    id: string;
    geometry: GeoJSON.Polygon;
    properties: HexagonoProperties;
  }>;
}

export interface HexagonoDetalle {
  h3_index: string;
  zona: { id: string; nombre: string; estado: string; descripcion: string };
  centro: { lat: number; lon: number };
  contexto: {
    poblacion: number;
    escuelas_5km: number;
    hospitales_5km: number;
    area_protegida: boolean;
    proyectos_mia: number;
  };
  riesgo: {
    indice_total: number;
    categoria: string;
    componente_carga: number;
    componente_tendencia: number;
    componente_vulnerabilidad: number;
    componente_presion: number;
  } | null;
  mediciones: Array<{
    fecha: string;
    contaminante: string;
    valor: number;
    unidad: string;
  }>;
  proyectos: Array<{
    id: string;
    nombre: string;
    empresa: string | null;
    sector: string | null;
    estado_proyecto: string | null;
    descripcion: string | null;
    enlace_oficial: string | null;
  }>;
}

export interface Reporte {
  id: number;
  titulo: string;
  contenido_md: string;
  creado_en: string;
  cached: boolean;
}

// ============================================================
// Hooks
// ============================================================

export function useZonas() {
  return useQuery<ZonasResponse>({
    queryKey: ["zonas"],
    queryFn: async () => {
      const r = await fetch(`${API_URL}/zonas`);
      if (!r.ok) throw new Error("Error cargando zonas");
      return r.json();
    },
  });
}

export function useHexagonosDeZona(zonaId: string | null) {
  return useQuery<HexagonosResponse>({
    queryKey: ["hexagonos", zonaId],
    queryFn: async () => {
      if (!zonaId) throw new Error("Sin zona");
      const r = await fetch(`${API_URL}/zonas/${zonaId}/hexagonos`);
      if (!r.ok) throw new Error("Error cargando hexágonos");
      return r.json();
    },
    enabled: !!zonaId,
  });
}

export function useDetalleHexagono(h3Index: string | null) {
  return useQuery<HexagonoDetalle>({
    queryKey: ["hexagono", h3Index],
    queryFn: async () => {
      if (!h3Index) throw new Error("Sin hexágono");
      const r = await fetch(`${API_URL}/hexagonos/${h3Index}`);
      if (!r.ok) throw new Error("Error cargando hexágono");
      return r.json();
    },
    enabled: !!h3Index,
  });
}

export function useGenerarReporte() {
  return useMutation<Reporte, Error, string>({
    mutationFn: async (h3Index) => {
      const r = await fetch(`${API_URL}/hexagonos/${h3Index}/reporte`, {
        method: "POST",
      });
      if (!r.ok) throw new Error("Error generando reporte");
      return r.json();
    },
  });
}

export function useReportesRecientes(limit = 20) {
  return useQuery({
    queryKey: ["reportes-recientes", limit],
    queryFn: async () => {
      const r = await fetch(`${API_URL}/reportes/recientes?limit=${limit}`);
      if (!r.ok) throw new Error("Error cargando reportes");
      return r.json();
    },
  });
}

export function useAlertasRecientes(limit = 50) {
  return useQuery({
    queryKey: ["alertas-recientes", limit],
    queryFn: async () => {
      const r = await fetch(`${API_URL}/alertas/recientes?limit=${limit}`);
      if (!r.ok) throw new Error("Error cargando alertas");
      return r.json();
    },
  });
}
