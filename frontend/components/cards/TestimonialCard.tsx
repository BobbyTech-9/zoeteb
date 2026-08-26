import Image from "next/image";

import type { TestimonialItem } from "@/lib/api";

export default function TestimonialCard({ testimonial }: { testimonial: TestimonialItem }) {
  return (
    <div className="relative flex h-full flex-col rounded-md border border-border bg-surface p-6">
      {testimonial.is_demo && (
        <span className="absolute right-4 top-4 rounded-sm border border-alert px-2 py-0.5 font-mono text-[10px] uppercase tracking-widest text-alert">
          Demo
        </span>
      )}

      {testimonial.rating && (
        <p className="font-mono text-xs text-signal">{"★".repeat(testimonial.rating)}</p>
      )}
      <p className="mt-3 flex-1 text-sm leading-relaxed text-text-muted">&ldquo;{testimonial.testimonial_text}&rdquo;</p>

      <div className="mt-6 flex items-center gap-3">
        {testimonial.photo && (
          <div className="relative h-10 w-10 overflow-hidden rounded-full bg-surface-raised">
            <Image src={testimonial.photo} alt="" fill className="object-cover" />
          </div>
        )}
        <div>
          <p className="text-sm font-semibold text-text">{testimonial.client_name}</p>
          <p className="font-mono text-[11px] uppercase tracking-widest text-text-faint">
            {[testimonial.client_position, testimonial.client_company].filter(Boolean).join(" · ")}
          </p>
        </div>
      </div>
    </div>
  );
}
