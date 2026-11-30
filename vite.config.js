import { defineConfig } from "vite";

// GitHub Pages serves this project at /world-globe/. Local dev uses /.
export default defineConfig({
  base: process.env.VITE_BASE || "/",
  server: { host: "0.0.0.0", port: 5173 },
  preview: { host: "0.0.0.0", port: 4173 },
  build: {
    sourcemap: false,
    chunkSizeWarningLimit: 4000,
  },
});
