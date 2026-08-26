import type { Config } from "tailwindcss";

/**
 * Design tokens for ZOETEB. Dark, technical, engineering-company
 * aesthetic per the brand brief (Section 5) — not a default dark theme,
 * a specific one: deep charcoal-navy rather than pure black, a single
 * cyan "signal" accent used sparingly (not neon, not everywhere), and
 * a blue "circuit" secondary for links/traces. Amber exists only for
 * status/alert states — tying back to the "Breach" pillar of the
 * ZOETEB acronym without turning the whole UI into a security-tool
 * red/black cliché.
 */
const config: Config = {
  darkMode: "class",
  content: [
    "./app/**/*.{ts,tsx}",
    "./components/**/*.{ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        bg: "#0A0E14",
        surface: "#121822",
        "surface-raised": "#1A2230",
        border: "#232B3A",
        text: {
          DEFAULT: "#EAF0F6",
          muted: "#8B96A8",
          faint: "#5C6779",
        },
        signal: {
          DEFAULT: "#22D3C0",
          dim: "#1B9E90",
        },
        circuit: {
          DEFAULT: "#2F6FED",
          dim: "#24509E",
        },
        alert: "#F5A623",
        danger: "#E5484D",
      },
      fontFamily: {
        display: ["var(--font-space-grotesk)", "system-ui", "sans-serif"],
        body: ["var(--font-inter)", "system-ui", "sans-serif"],
        mono: ["var(--font-ibm-plex-mono)", "ui-monospace", "monospace"],
      },
      backgroundImage: {
        // Fine technical grid pattern (Section 5) — used as a subtle
        // full-bleed background texture, never as a decorative block.
        "grid-pattern":
          "linear-gradient(to right, #1A2230 1px, transparent 1px), linear-gradient(to bottom, #1A2230 1px, transparent 1px)",
      },
      backgroundSize: {
        grid: "40px 40px",
      },
      animation: {
        "pulse-slow": "pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite",
      },
    },
  },
  plugins: [],
};

export default config;
