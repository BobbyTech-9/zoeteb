"use client";

import Button from "@/components/ui/Button";
import Eyebrow from "@/components/ui/Eyebrow";

export default function Error({ error, reset }: { error: Error & { digest?: string }; reset: () => void }) {
  return (
    <div className="bg-grid flex min-h-[60vh] flex-col items-center justify-center px-6 text-center">
      <Eyebrow>Error</Eyebrow>
      <h1 className="mt-3 text-3xl font-semibold text-text">Something went wrong</h1>
      <p className="mt-3 max-w-md text-text-muted">
        We hit an unexpected error loading this page. You can try again, or head back to the homepage.
      </p>
      <div className="mt-8 flex gap-4">
        <button
          type="button"
          onClick={reset}
          className="rounded-sm bg-signal px-6 py-3 font-mono text-xs uppercase tracking-widest text-bg transition-colors hover:bg-signal-dim"
        >
          Try Again
        </button>
        <Button href="/" variant="secondary">
          Back to Home
        </Button>
      </div>
    </div>
  );
}
