import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  base: './',
  plugins: [react()],
  define: { global: 'globalThis' },
  resolve: { alias: { buffer: 'buffer/' } },
  build: { outDir: '../docs', emptyOutDir: true, chunkSizeWarningLimit: 3000, target: 'es2022' },
});
