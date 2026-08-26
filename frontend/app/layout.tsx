import type { Metadata } from "next";
import { IBM_Plex_Mono, Inter, Space_Grotesk } from "next/font/google";

import Footer from "@/components/layout/Footer";
import Navbar from "@/components/layout/Navbar";
import { getCompanySettings } from "@/lib/api";

import "./globals.css";

const spaceGrotesk = Space_Grotesk({
  subsets: ["latin"],
  variable: "--font-space-grotesk",
  weight: ["500", "600", "700"],
});

const inter = Inter({
  subsets: ["latin"],
  variable: "--font-inter",
  weight: ["400", "500", "600"],
});

const ibmPlexMono = IBM_Plex_Mono({
  subsets: ["latin"],
  variable: "--font-ibm-plex-mono",
  weight: ["400", "500"],
});

export async function generateMetadata(): Promise<Metadata> {
  const company = await getCompanySettings();
  return {
    title: {
      default: `${company.company_name} — ${company.tagline}`,
      template: `%s | ${company.company_name}`,
    },
    description: company.footer_description || company.tagline,
  };
}

export default async function RootLayout({ children }: { children: React.ReactNode }) {
  const company = await getCompanySettings();

  return (
    <html lang="en" className={`${spaceGrotesk.variable} ${inter.variable} ${ibmPlexMono.variable}`}>
      <body>
        <Navbar company={company} />
        <main>{children}</main>
        <Footer company={company} />
      </body>
    </html>
  );
}
