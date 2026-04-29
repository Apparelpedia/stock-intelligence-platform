import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Stock Intelligence Platform",
  description: "A stock analysis dashboard with scoring and signals.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
