import { createWorker } from "./server";

const port = Number(process.env.PORT ?? 4310);
if (!Number.isInteger(port) || port < 1 || port > 65535) {
  console.error(`[local-worker] PORT tidak valid: ${process.env.PORT ?? ""}`);
  process.exit(1);
}

const { server, info } = createWorker();

server.on("error", (error: NodeJS.ErrnoException) => {
  if (error.code === "EADDRINUSE") {
    console.error(`[local-worker] Port ${port} sudah dipakai. Set PORT ke port lain lalu jalankan ulang.`);
  } else {
    console.error("[local-worker] Gagal menjalankan server:", error.message);
  }
  process.exit(1);
});

server.listen(port, "127.0.0.1", () => {
  console.log(`[local-worker] Mendengarkan di http://127.0.0.1:${port} (loopback saja)`);
  console.log(`[local-worker] Data proyek: ${info.dataDir}`);
  console.log(`[local-worker] Origin UI diizinkan: ${info.allowedOrigins.join(", ")}`);
});

let shuttingDown = false;
function shutdown(): void {
  if (shuttingDown) return;
  shuttingDown = true;
  server.close(() => process.exit(0));
  setTimeout(() => process.exit(0), 3000).unref();
}
process.on("SIGINT", shutdown);
process.on("SIGTERM", shutdown);
