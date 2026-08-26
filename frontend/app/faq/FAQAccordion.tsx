"use client";

import { useState } from "react";

import type { FAQItem } from "@/lib/api";

export default function FAQAccordion({ faqs }: { faqs: FAQItem[] }) {
  const [openId, setOpenId] = useState<number | null>(faqs[0]?.id ?? null);

  return (
    <div className="divide-y divide-border border-y border-border">
      {faqs.map((faq) => {
        const isOpen = openId === faq.id;
        return (
          <div key={faq.id}>
            <button
              type="button"
              className="flex w-full items-center justify-between py-5 text-left"
              aria-expanded={isOpen}
              onClick={() => setOpenId(isOpen ? null : faq.id)}
            >
              <span className="pr-4 font-medium text-text">{faq.question}</span>
              <span aria-hidden="true" className="font-mono text-signal">
                {isOpen ? "−" : "+"}
              </span>
            </button>
            {isOpen && <p className="pb-5 text-sm leading-relaxed text-text-muted">{faq.answer}</p>}
          </div>
        );
      })}
    </div>
  );
}
