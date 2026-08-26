"use client";

import { useState, type FormEvent } from "react";

import type { ServiceListItem } from "@/lib/api";
import { ApiError, submitInquiry } from "@/lib/api";

export default function ContactForm({ services }: { services: ServiceListItem[] }) {
  const [status, setStatus] = useState<"idle" | "submitting" | "success" | "error">("idle");
  const [errorMessage, setErrorMessage] = useState<string | null>(null);

  async function handleSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setStatus("submitting");
    setErrorMessage(null);

    const form = e.currentTarget;
    const formData = new FormData(form);
    const consent = formData.get("consent") === "on";
    const attachment = formData.get("attachment") as File | null;

    try {
      await submitInquiry(
        {
          full_name: String(formData.get("full_name") ?? ""),
          company: String(formData.get("company") ?? ""),
          email: String(formData.get("email") ?? ""),
          phone: String(formData.get("phone") ?? ""),
          country: String(formData.get("country") ?? ""),
          service_required: formData.get("service_required") ? Number(formData.get("service_required")) : undefined,
          project_type: String(formData.get("project_type") ?? ""),
          budget_range: String(formData.get("budget_range") ?? ""),
          message: String(formData.get("message") ?? ""),
          consent,
        },
        attachment && attachment.size > 0 ? attachment : undefined
      );
      setStatus("success");
      form.reset();
    } catch (err) {
      setStatus("error");
      setErrorMessage(err instanceof ApiError ? "Something went wrong submitting the form. Please try again." : "Network error — please try again.");
    }
  }

  if (status === "success") {
    return (
      <div className="rounded-md border border-signal/40 bg-surface p-8">
        <p className="font-mono text-xs uppercase tracking-widest text-signal">Message Sent</p>
        <p className="mt-2 text-text-muted">Thanks for reaching out — our team will get back to you shortly.</p>
      </div>
    );
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-5">
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2">
        <Field label="Full Name" name="full_name" required />
        <Field label="Company" name="company" />
      </div>
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2">
        <Field label="Email" name="email" type="email" required />
        <Field label="Phone" name="phone" type="tel" />
      </div>
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2">
        <Field label="Country" name="country" />
        <div>
          <label className="font-mono text-xs uppercase tracking-widest text-text-muted" htmlFor="service_required">
            Service Required
          </label>
          <select
            id="service_required"
            name="service_required"
            className="mt-2 w-full rounded-sm border border-border bg-bg px-3 py-2 text-sm text-text focus:border-signal"
          >
            <option value="">Select a service (optional)</option>
            {services.map((s) => (
              <option key={s.id} value={s.id}>
                {s.name}
              </option>
            ))}
          </select>
        </div>
      </div>
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2">
        <Field label="Project Type" name="project_type" />
        <Field label="Budget Range" name="budget_range" placeholder="e.g. $10k–50k" />
      </div>

      <div>
        <label className="font-mono text-xs uppercase tracking-widest text-text-muted" htmlFor="message">
          Message
        </label>
        <textarea
          id="message"
          name="message"
          required
          rows={5}
          className="mt-2 w-full rounded-sm border border-border bg-bg px-3 py-2 text-sm text-text focus:border-signal"
        />
      </div>

      <div>
        <label className="font-mono text-xs uppercase tracking-widest text-text-muted" htmlFor="attachment">
          Attachment (optional)
        </label>
        <input id="attachment" name="attachment" type="file" className="mt-2 block text-sm text-text-muted" />
      </div>

      <label className="flex items-start gap-3 text-sm text-text-muted">
        <input type="checkbox" name="consent" required className="mt-1" />
        I consent to ZOETEB contacting me and processing this information to respond to my inquiry.
      </label>

      {status === "error" && errorMessage && <p className="text-sm text-danger">{errorMessage}</p>}

      <button
        type="submit"
        disabled={status === "submitting"}
        className="rounded-sm bg-signal px-6 py-3 font-mono text-xs uppercase tracking-widest text-bg transition-colors hover:bg-signal-dim disabled:opacity-50"
      >
        {status === "submitting" ? "Sending…" : "Send Message"}
      </button>
    </form>
  );
}

function Field({
  label,
  name,
  type = "text",
  required,
  placeholder,
}: {
  label: string;
  name: string;
  type?: string;
  required?: boolean;
  placeholder?: string;
}) {
  return (
    <div>
      <label className="font-mono text-xs uppercase tracking-widest text-text-muted" htmlFor={name}>
        {label}
      </label>
      <input
        id={name}
        name={name}
        type={type}
        required={required}
        placeholder={placeholder}
        className="mt-2 w-full rounded-sm border border-border bg-bg px-3 py-2 text-sm text-text focus:border-signal"
      />
    </div>
  );
}
