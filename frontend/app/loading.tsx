export default function Loading() {
  return (
    <div className="animate-pulse px-6 py-20">
      <div className="mx-auto max-w-7xl">
        <div className="h-4 w-32 rounded bg-surface-raised" />
        <div className="mt-4 h-10 w-2/3 rounded bg-surface-raised" />
        <div className="mt-8 grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
          {Array.from({ length: 6 }).map((_, i) => (
            <div key={i} className="h-56 rounded-md border border-border bg-surface" />
          ))}
        </div>
      </div>
    </div>
  );
}
