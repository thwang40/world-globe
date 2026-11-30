import path from "node:path";
import { fileURLToPath } from "node:url";
import { defineConfig } from "vite";
import serveStatic from "serve-static";

const cesiumBuild = path.resolve(fileURLToPath(new URL(".", import.meta.url)), "node_modules/cesium/Build/Cesium");
const cesiumParts = ["Assets", "ThirdParty", "Workers", "Widgets", "Cesium.js"];

function cesiumStatic() {
  return {
    name: "cesium-static",
    configureServer(server) {
      const base = server.config.base || "/";
      const mount = `${base.endsWith("/") ? base : `${base}/`}cesium`;
      server.middlewares.use(mount, serveStatic(cesiumBuild, { index: false }));
    },
    async closeBundle() {
      const { cp } = await import("node:fs/promises");
      const outDir = path.resolve("dist/cesium");
      await Promise.all(cesiumParts.map((name) => cp(path.join(cesiumBuild, name), path.join(outDir, name), { recursive: true })));
    },
  };
}

// GitHub Pages serves this project at /world-globe/. Local dev uses /.
export default defineConfig({
  base: process.env.VITE_BASE || "/",
  plugins: [cesiumStatic()],
  server: { host: "0.0.0.0", port: 5173 },
  preview: { host: "0.0.0.0", port: 4173 },
  build: {
    sourcemap: false,
    chunkSizeWarningLimit: 4000,
  },
});
