import Link from "next/link";

interface ButtonProps {
  href: string;
  children: React.ReactNode;
  variant?: "primary" | "secondary";
}

export default function Button({ href, children, variant = "primary" }: ButtonProps) {
  const base = "inline-block rounded-sm px-6 py-3 font-mono text-xs uppercase tracking-widest transition-colors";
  const styles =
    variant === "primary"
      ? "bg-signal text-bg hover:bg-signal-dim"
      : "border border-border text-text hover:border-signal hover:text-signal";

  return (
    <Link href={href} className={`${base} ${styles}`}>
      {children}
    </Link>
  );
}
