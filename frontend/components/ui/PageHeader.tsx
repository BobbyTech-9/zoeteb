import Eyebrow from "./Eyebrow";

export default function PageHeader({
  eyebrow,
  title,
  description,
}: {
  eyebrow: string;
  title: string;
  description?: string;
}) {
  return (
    <div className="bg-grid border-b border-border px-6 py-16">
      <div className="mx-auto max-w-7xl">
        <Eyebrow>{eyebrow}</Eyebrow>
        <h1 className="mt-3 text-4xl font-semibold text-text">{title}</h1>
        {description && <p className="mt-4 max-w-2xl text-base text-text-muted">{description}</p>}
      </div>
    </div>
  );
}
