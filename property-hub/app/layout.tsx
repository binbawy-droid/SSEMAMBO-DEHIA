import type { Metadata } from "next";
import "./globals.css";
export const metadata: Metadata = {
  title: "BINBAWY PROPERTY HUB | Find a place anywhere",
  description: "A global marketplace for homes, apartments, land and commercial property to rent or buy.",
  metadataBase: new URL("https://binbawy-property-hub.vercel.app"),
  openGraph: { title: "BINBAWY PROPERTY HUB", description: "Discover property. Connect directly.", type: "website" }
};
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><body>{children}</body></html>;
}