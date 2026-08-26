"use client";

/**
 * Unlike app/error.tsx (which handles errors inside a page, still
 * wrapped by the root layout's Navbar/Footer), this catches errors in
 * the root layout itself — most likely getCompanySettings() failing in
 * app/layout.tsx, since that fetch runs on every single page. Because
 * it replaces the layout entirely, it has to render its own <html>/
 * <body> and can't rely on the font variables layout.tsx sets up.
 */
export default function GlobalError({ reset }: { error: Error & { digest?: string }; reset: () => void }) {
  return (
    <html lang="en">
      <body style={{ background: "#0A0E14", color: "#EAF0F6", fontFamily: "system-ui, sans-serif" }}>
        <div
          style={{
            minHeight: "100vh",
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "center",
            textAlign: "center",
            padding: "24px",
          }}
        >
          <p style={{ fontSize: "12px", letterSpacing: "0.1em", textTransform: "uppercase", color: "#22D3C0" }}>
            Critical Error
          </p>
          <h1 style={{ marginTop: "12px", fontSize: "28px", fontWeight: 600 }}>Site temporarily unavailable</h1>
          <p style={{ marginTop: "12px", maxWidth: "420px", color: "#8B96A8" }}>
            Something went wrong loading the site. This usually means the backend API is unreachable.
          </p>
          <button
            type="button"
            onClick={reset}
            style={{
              marginTop: "24px",
              padding: "12px 24px",
              background: "#22D3C0",
              color: "#0A0E14",
              border: "none",
              borderRadius: "2px",
              fontFamily: "ui-monospace, monospace",
              fontSize: "12px",
              textTransform: "uppercase",
              letterSpacing: "0.1em",
              cursor: "pointer",
            }}
          >
            Try Again
          </button>
        </div>
      </body>
    </html>
  );
}
