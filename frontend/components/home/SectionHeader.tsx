export default function SectionHeader({
  heading,
  subheading,
  fallbackHeading,
}: {
  heading: string;
  subheading: string;
  fallbackHeading: string;
}) {
  return (
    <div className="mx-auto max-w-2xl text-center">
      <h2 className="text-3xl font-semibold text-text">{heading || fallbackHeading}</h2>
      {subheading && <p className="mt-3 text-base text-text-muted">{subheading}</p>}
    </div>
  );
}
