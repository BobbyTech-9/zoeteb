"use client";

import { useState, type FormEvent } from "react";

import type { CategoryRef, ServiceListItem } from "@/lib/api";
import { ApiError, submitQuoteRequest } from "@/lib/api";

export default function QuoteForm({
  services,
  disciplines,
  preselectedServiceId,
}: {
  services: ServiceListItem[];
  disciplines: CategoryRef[];
  preselectedServiceId?: number;
}) {
  const [status, setStatus] = useState<"idle" | "submitting" | "success" | "error">("idle");
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  const [selectedServices, setSelectedServices] = useState<number[]>(
    preselectedServiceId ? [preselectedServiceId] : []
  );

  function toggleService(id: number) {
    setSelectedServices((prev) => (prev.includes(id) ? prev.filter((s) => s !== id) : [...prev, id]));
  }

  async function handleSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setStatus("submitting");
    setErrorMessage(null);

    const form = e.currentTarget;
    const formData = new FormData(form);
    const consent = formData.get("consent") === "on";
    const documentsInput = form.elements.namedItem("documents") as HTMLInputElement;
    const files = documentsInput?.files ? Array.from(documentsInput.files) : [];

    try {
      await submitQuoteRequest(
        {
          full_name: String(formData.get("full_name") ?? ""),
          company: String(formData.get("company") ?? ""),
          email: String(formData.get("email") ?? ""),
          phone: String(formData.get("phone") ?? ""),
          country: String(formData.get("country") ?? ""),
          project_description: String(formData.get("project_description") ?? ""),
          engineering_discipline: formData.get("engineering_discipline")
            ? Number(formData.get("engineering_discipline"))
            : undefined,
          required_services: selectedServices,
          expected_timeline: String(formData.get("expected_timeline") ?? ""),
          location: String(formData.get("location") ?? ""),
          budget_range: String(formData.get("budget_range") ?? ""),
          additional_requirements: String(formData.get("additional_requirements") ?? ""),
          consent,
        },
        files
      );
      setStatus("success");
      form.reset();
      setSelectedServices([]);
    } catch (err) {
      setStatus("error");
      setErrorMessage(err instanceof ApiError ? "Something went wrong submitting the form. Please try again." : "Network error — please try again.");
    }
  }

  if (status === "success") {
    return (
      <div className="rounded-md border border-signal/40 bg-surface p-8">
        <p className="font-mono text-xs uppercase tracking-widest text-signal">Request Received</p>
        <p className="mt-2 text-text-muted">Thanks — our team will review your project and follow up shortly.</p>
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

      <div>
        <label className="font-mono text-xs uppercase tracking-widest text-text-muted" htmlFor="project_description">
          Project Description
        </label>
        <textarea
          id="project_description"
          name="project_description"
          required
          rows={4}
          className="mt-2 w-full rounded-sm border border-border bg-bg px-3 py-2 text-sm text-text focus:border-signal"
        />
      </div>

      <div>
        <label className="font-mono text-xs uppercase tracking-widest text-text-muted" htmlFor="engineering_discipline">
          Engineering Discipline
        </label>
        <select
          id="engineering_discipline"
          name="engineering_discipline"
          className="mt-2 w-full rounded-sm border border-border bg-bg px-3 py-2 text-sm text-text focus:border-signal"
        >
          <option value="">Select a discipline (optional)</option>
          {disciplines.map((d) => (
            <option key={d.id} value={d.id}>
              {d.name}
            </option>
          ))}
        </select>
      </div>

      {services.length > 0 && (
        <div>
          <p className="font-mono text-xs uppercase tracking-widest text-text-muted">Required Services</p>
          <div className="mt-2 flex flex-wrap gap-2">
            {services.map((s) => (
              <button
                key={s.id}
                type="button"
                onClick={() => toggleService(s.id)}
                className={`rounded-full border px-3 py-1.5 font-mono text-[11px] uppercase tracking-widest transition-colors ${
                  selectedServices.includes(s.id)
                    ? "border-signal text-signal"
                    : "border-border text-text-muted hover:text-signal"
                }`}
              >
                {s.name}
              </button>
            ))}
          </div>
        </div>
      )}

      <div className="grid grid-cols-1 gap-5 sm:grid-cols-3">
        <Field label="Expected Timeline" name="expected_timeline" placeholder="e.g. 3 months" />
        <Field label="Location" name="location" />
        <Field label="Budget Range" name="budget_range" placeholder="e.g. $10k–50k" />
      </div>

      <div>
        <label className="font-mono text-xs uppercase tracking-widest text-text-muted" htmlFor="additional_requirements">
          Additional Requirements
        </label>
        <textarea
          id="additional_requirements"
          name="additional_requirements"
          rows={3}
          className="mt-2 w-full rounded-sm border border-border bg-bg px-3 py-2 text-sm text-text focus:border-signal"
        />
      </div>

      <div>
        <label className="font-mono text-xs uppercase tracking-widest text-text-muted" htmlFor="documents">
          Supporting Documents (optional, multiple allowed)
        </label>
        <input id="documents" name="documents" type="file" multiple className="mt-2 block text-sm text-text-muted" />
      </div>

      <label className="flex items-start gap-3 text-sm text-text-muted">
        <input type="checkbox" name="consent" required className="mt-1" />
        I consent to ZOETEB contacting me and processing this information to prepare a quote.
      </label>

      {status === "error" && errorMessage && <p className="text-sm text-danger">{errorMessage}</p>}

      <button
        type="submit"
        disabled={status === "submitting"}
        className="rounded-sm bg-signal px-6 py-3 font-mono text-xs uppercase tracking-widest text-bg transition-colors hover:bg-signal-dim disabled:opacity-50"
      >
        {status === "submitting" ? "Submitting…" : "Request Engineering Consultation"}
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
