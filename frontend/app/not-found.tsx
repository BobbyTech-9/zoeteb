import Button from "@/components/ui/Button";
import Eyebrow from "@/components/ui/Eyebrow";

export default function NotFound() {
  return (
    <div className="bg-grid flex min-h-[60vh] flex-col items-center justify-center px-6 text-center">
      <Eyebrow>404</Eyebrow>
      <h1 className="mt-3 text-3xl font-semibold text-text">Page not found</h1>
      <p className="mt-3 max-w-md text-text-muted">
        The page you&apos;re looking for doesn&apos;t exist, or may have been moved.
      </p>
      <div className="mt-8">
        <Button href="/">Back to Home</Button>
      </div>
    </div>
  );
}
