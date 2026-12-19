import type { Metadata } from "next";
import type { ReactNode } from "react";
import "./globals.css";

export const metadata: Metadata = {
  title: "Motion Desk — MY-DESK-VIDEO",
  description: "Workspace video lokal-first: pilih gaya, tulis naskah, unggah audio, preview tersinkron, dan catat revisi per timestamp.",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="id">
      <body>{children}</body>
    </html>
  );
}
