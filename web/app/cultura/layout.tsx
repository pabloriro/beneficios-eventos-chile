import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Eventos Culturales - Beneficiate",
  description: "Descubre eventos culturales en tu región de Chile",
};

export default function CulturaLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return <>{children}</>;
}
