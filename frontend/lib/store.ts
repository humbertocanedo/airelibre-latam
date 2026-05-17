/**
 * lib/store.ts - Estado global con zustand
 */

import { create } from "zustand";

interface HexagonStoreState {
  zonaActiva: string | null;
  hexagonoSeleccionado: string | null;
  setZonaActiva: (zona: string | null) => void;
  setHexagonoSeleccionado: (h3: string | null) => void;
  reset: () => void;
}

export const useHexagonStore = create<HexagonStoreState>((set) => ({
  zonaActiva: "topolobampo", // arrancar en caso ancla
  hexagonoSeleccionado: null,
  setZonaActiva: (zona) =>
    set({ zonaActiva: zona, hexagonoSeleccionado: null }),
  setHexagonoSeleccionado: (h3) => set({ hexagonoSeleccionado: h3 }),
  reset: () => set({ zonaActiva: null, hexagonoSeleccionado: null }),
}));
