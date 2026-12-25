import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import { address } from "./address.json";

export default defineConfig(({ isSsrBuild }) => ({
  plugins: [react()],
  base: new URL(address).pathname,
  server: { open: false, fs: { allow: [".."] } }, // the data, the logos and the font lie beside this folder
  build: { copyPublicDir: !isSsrBuild, assetsInlineLimit: 0 },
}));
