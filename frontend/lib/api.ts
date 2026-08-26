/**
 * Central API client. Every request to the Django backend goes through
 * `apiFetch` so the base URL, error handling, and JSON parsing live in
 * one place instead of being repeated in every page/component.
 *
 * Types here mirror the DRF serializers built in the backend phases —
 * e.g. ServiceListItem matches apps.services.serializers.ServiceListSerializer.
 * Keep them in sync if a serializer's fields change.
 */

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000/api";

export class ApiError extends Error {
  status: number;
  constructor(message: string, status: number) {
    super(message);
    this.status = status;
  }
}

async function apiFetch<T>(path: string, options?: RequestInit): Promise<T> {
  // Pull `next` out separately and merge it explicitly — spreading
  // `...options` and then setting a hardcoded `next` afterward would
  // silently overwrite any revalidate value a caller passed in, since
  // object spread order means the later key always wins.
  const { next, ...restOptions } = options ?? {};

  const res = await fetch(`${API_BASE_URL}${path}`, {
    ...restOptions,
    headers: {
      "Content-Type": "application/json",
      ...options?.headers,
    },
    // Public content endpoints are safe to cache briefly by default;
    // callers (e.g. getCompanySettings) can override via `next`.
    next: { revalidate: 60, ...next },
  });

  if (!res.ok) {
    throw new ApiError(`API request failed: ${res.status} ${res.statusText}`, res.status);
  }
  return res.json() as Promise<T>;
}

// --- Shared shapes -----------------------------------------------------
export interface CategoryRef {
  id: number;
  name: string;
  slug: string;
}

export interface Paginated<T> {
  count: number;
  next: string | null;
  previous: string | null;
  results: T[];
}

// --- Services (matches apps.services.serializers) -----------------------
export interface ServiceListItem {
  id: number;
  name: string;
  slug: string;
  category: CategoryRef | null;
  short_description: string;
  icon: string;
  cover_image: string | null;
  is_featured: boolean;
  display_order: number;
}

export interface ServiceDetail extends Omit<ServiceListItem, "short_description"> {
  short_description: string;
  full_description: string;
  technologies: CategoryRef[];
  features: { id: number; text: string; display_order: number }[];
  industries: CategoryRef[];
  seo_title: string;
  seo_description: string;
}

export function getServices(params?: { category?: string; featured?: boolean }) {
  const qs = new URLSearchParams();
  if (params?.category) qs.set("category", params.category);
  if (params?.featured !== undefined) qs.set("featured", String(params.featured));
  const suffix = qs.toString() ? `?${qs}` : "";
  return apiFetch<Paginated<ServiceListItem>>(`/services/${suffix}`);
}

export function getService(slug: string) {
  return apiFetch<ServiceDetail>(`/services/${slug}/`);
}

// --- Homepage (matches apps.homepage.views.HomepageView) ----------------
export interface HomepageSectionData {
  type: string;
  heading: string;
  subheading: string;
  display_order: number;
  [key: string]: unknown; // section-specific payload (items, hero, etc.)
}

export interface HeroSectionData extends HomepageSectionData {
  type: "HERO";
  hero: {
    title: string;
    subtitle: string;
    media: string | null;
    primary_cta: { label: string; url: string };
    secondary_cta: { label: string; url: string };
  };
}

export interface ItemsSectionData extends HomepageSectionData {
  items: Record<string, unknown>[];
}

// --- Projects (matches apps.projects.serializers.ProjectListSerializer) ---
export interface ProjectListItem {
  id: number;
  name: string;
  slug: string;
  category: CategoryRef | null;
  status: string;
  summary: string;
  cover_image: string | null;
  client_name: string | null;
  is_case_study: boolean;
  is_featured: boolean;
  start_date: string | null;
  completion_date: string | null;
}

export function getProjects(params?: { category?: string; status?: string; featured?: boolean }) {
  const qs = new URLSearchParams();
  if (params?.category) qs.set("category", params.category);
  if (params?.status) qs.set("status", params.status);
  if (params?.featured !== undefined) qs.set("featured", String(params.featured));
  const suffix = qs.toString() ? `?${qs}` : "";
  return apiFetch<Paginated<ProjectListItem>>(`/projects/${suffix}`);
}

export interface ProjectImage {
  id: number;
  image: string;
  image_type: "PHOTO" | "DIAGRAM" | "SCREENSHOT";
  caption: string;
  is_cover: boolean;
}

export interface ProjectDetail {
  id: number;
  name: string;
  slug: string;
  category: CategoryRef | null;
  location: string;
  status: string;
  client_name: string | null;
  start_date: string | null;
  completion_date: string | null;
  summary: string;
  problem: string;
  engineering_approach: string;
  system_architecture: string;
  implementation: string;
  testing: string;
  results: string;
  technologies: CategoryRef[];
  related_services: ServiceListItem[];
  images: ProjectImage[];
  documents: { id: number; title: string; file: string }[];
  metrics: { id: number; label: string; value: string }[];
  industries: CategoryRef[];
  is_case_study: boolean;
  is_featured: boolean;
  seo_title: string;
  seo_description: string;
}

export function getProject(slug: string) {
  return apiFetch<ProjectDetail>(`/projects/${slug}/`);
}

// --- Industries (matches apps.industries.serializers.IndustryListSerializer) ---
export interface IndustryListItem {
  id: number;
  name: string;
  slug: string;
  cover_image: string | null;
  display_order: number;
}

export function getIndustries() {
  return apiFetch<Paginated<IndustryListItem>>("/industries/");
}

export interface IndustryDetail {
  id: number;
  name: string;
  slug: string;
  cover_image: string | null;
  description: string;
  challenges: string;
  solutions: string;
  gallery_images: { id: number; image: string; caption: string }[];
  services: ServiceListItem[];
  projects: ProjectListItem[];
  seo_title: string;
  seo_description: string;
}

export function getIndustry(slug: string) {
  return apiFetch<IndustryDetail>(`/industries/${slug}/`);
}

// --- Labs (matches apps.labs.serializers.LabProjectListSerializer) ---
export interface LabProjectListItem {
  id: number;
  name: string;
  slug: string;
  research_area: CategoryRef | null;
  status: string;
  progress: number;
  cover_image: string | null;
  is_featured: boolean;
  start_date: string | null;
}

export function getLabProjects() {
  return apiFetch<Paginated<LabProjectListItem>>("/labs/");
}

export interface LabProjectDetail {
  id: number;
  name: string;
  slug: string;
  research_area: CategoryRef | null;
  description: string;
  status: string;
  progress: number;
  technologies: CategoryRef[];
  images: { id: number; image: string; caption: string; is_cover: boolean }[];
  publications: { id: number; title: string; authors: string; venue: string; url: string; publication_date: string | null }[];
  start_date: string | null;
  completion_date: string | null;
  is_featured: boolean;
  seo_title: string;
  seo_description: string;
}

export function getLabProject(slug: string) {
  return apiFetch<LabProjectDetail>(`/labs/${slug}/`);
}

// --- Testimonials (matches apps.testimonials_faq.serializers.TestimonialSerializer) ---
export interface TestimonialItem {
  id: number;
  client_name: string;
  client_company: string;
  client_position: string;
  testimonial_text: string;
  photo: string | null;
  rating: number | null;
  is_demo: boolean;
  is_featured: boolean;
}

export function getTestimonials() {
  return apiFetch<Paginated<TestimonialItem>>("/testimonials/");
}

// --- Articles (matches apps.blog.serializers.ArticleListSerializer) ---
export interface ArticleListItem {
  id: number;
  title: string;
  slug: string;
  category: CategoryRef | null;
  author: { id: number; name: string } | null;
  excerpt: string;
  featured_image: string | null;
  published_date: string | null;
}

export function getArticles() {
  return apiFetch<Paginated<ArticleListItem>>("/articles/");
}

export interface ArticleDetail {
  id: number;
  title: string;
  slug: string;
  category: CategoryRef | null;
  tags: CategoryRef[];
  author: { id: number; name: string } | null;
  excerpt: string;
  content: string;
  featured_image: string | null;
  published_date: string | null;
  seo_title: string;
  seo_description: string;
}

export function getArticle(slug: string) {
  return apiFetch<ArticleDetail>(`/articles/${slug}/`);
}

// --- Team (matches apps.team.serializers.TeamMemberSerializer) ---------
export interface TeamMemberItem {
  id: number;
  name: string;
  slug: string;
  position: string;
  department: CategoryRef | null;
  biography: string;
  profile_image: string | null;
  public_email: string;
  linkedin_url: string;
  skills: CategoryRef[];
  display_order: number;
}

export function getTeamMembers() {
  return apiFetch<Paginated<TeamMemberItem>>("/team/");
}

// --- FAQ (matches apps.testimonials_faq.serializers.FAQSerializer) -----
export interface FAQItem {
  id: number;
  question: string;
  answer: string;
  display_order: number;
}

export function getFAQs() {
  return apiFetch<Paginated<FAQItem>>("/faqs/");
}

// --- Inquiries & Quotes (public write endpoints) -------------------------
// These POST to the InquiryCreateSerializer / QuoteRequestCreateSerializer
// shapes from the backend — deliberately narrower than the staff-facing
// read shape (see apps.inquiries.serializers for why: status/internal_notes
// aren't even acceptable input fields on the create endpoint).
export interface InquirySubmission {
  full_name: string;
  company?: string;
  email: string;
  phone?: string;
  country?: string;
  service_required?: number;
  project_type?: string;
  budget_range?: string;
  message: string;
  consent: boolean;
}

export async function submitInquiry(data: InquirySubmission, attachment?: File) {
  // Inquiry.attachment is an optional file upload — a JSON body can't
  // carry a file, so this needs multipart/form-data just like
  // submitQuoteRequest below, even though most inquiries won't attach
  // anything. Sending FormData either way keeps one code path instead
  // of branching between JSON and multipart based on whether a file
  // happens to be present.
  const formData = new FormData();
  Object.entries(data).forEach(([key, value]) => {
    if (value === undefined) return;
    formData.append(key, String(value));
  });
  if (attachment) formData.append("attachment", attachment);

  const res = await fetch(`${API_BASE_URL}/inquiries/`, { method: "POST", body: formData });
  if (!res.ok) throw new ApiError(`API request failed: ${res.status} ${res.statusText}`, res.status);
  return res.json() as Promise<{ id: number }>;
}

export interface QuoteRequestSubmission {
  full_name: string;
  company?: string;
  email: string;
  phone?: string;
  country?: string;
  project_description: string;
  engineering_discipline?: number;
  required_services?: number[];
  expected_timeline?: string;
  location?: string;
  budget_range?: string;
  additional_requirements?: string;
  consent: boolean;
}

export async function submitQuoteRequest(data: QuoteRequestSubmission, files?: File[]) {
  // Supporting documents need multipart/form-data (see backend's
  // QuoteRequestCreateSerializer.create(), which reads request.FILES),
  // so this one call can't reuse the JSON Content-Type apiFetch sets by
  // default — build the request directly rather than fighting that helper.
  const formData = new FormData();
  Object.entries(data).forEach(([key, value]) => {
    if (value === undefined) return;
    if (Array.isArray(value)) {
      value.forEach((v) => formData.append(key, String(v)));
    } else {
      formData.append(key, String(value));
    }
  });
  files?.forEach((file) => formData.append("documents", file));

  const res = await fetch(`${API_BASE_URL}/quotes/`, { method: "POST", body: formData });
  if (!res.ok) throw new ApiError(`API request failed: ${res.status} ${res.statusText}`, res.status);
  return res.json() as Promise<{ id: number }>;
}

// --- Global search (Section 35) -----------------------------------------
// Every ViewSet queried here already supports ?search= via its own
// search_fields on the backend (see each app's views.py) — this just
// fans out to the ones relevant to a site-wide search in parallel,
// rather than adding a dedicated backend search endpoint that would
// duplicate logic already sitting in each app.
export interface SearchResults {
  services: ServiceListItem[];
  projects: ProjectListItem[];
  articles: ArticleListItem[];
  industries: IndustryListItem[];
  labs: LabProjectListItem[];
}

export async function globalSearch(query: string): Promise<SearchResults> {
  const trimmed = query.trim();
  if (!trimmed) {
    return { services: [], projects: [], articles: [], industries: [], labs: [] };
  }

  const q = encodeURIComponent(trimmed);
  const [services, projects, articles, industries, labs] = await Promise.all([
    apiFetch<Paginated<ServiceListItem>>(`/services/?search=${q}`),
    apiFetch<Paginated<ProjectListItem>>(`/projects/?search=${q}`),
    apiFetch<Paginated<ArticleListItem>>(`/articles/?search=${q}`),
    apiFetch<Paginated<IndustryListItem>>(`/industries/?search=${q}`),
    apiFetch<Paginated<LabProjectListItem>>(`/labs/?search=${q}`),
  ]);

  return {
    services: services.results,
    projects: projects.results,
    articles: articles.results,
    industries: industries.results,
    labs: labs.results,
  };
}

export function getHomepage() {
  return apiFetch<{ sections: HomepageSectionData[] }>("/homepage/");
}

// --- Company settings (matches apps.core.serializers.CompanySettingsSerializer) ---
export interface CompanySettings {
  company_name: string;
  tagline: string;
  logo: string | null;
  favicon: string | null;
  email: string;
  phone: string;
  address: string;
  country: string;
  website: string;
  social_linkedin: string;
  social_twitter: string;
  social_facebook: string;
  social_youtube: string;
  social_github: string;
  business_hours: string;
  footer_description: string;
}

export function getCompanySettings() {
  // Revalidated hourly — this changes rarely and every page needs it
  // for the header/footer, so a longer cache than the 60s default
  // avoids hammering the backend on every request.
  return apiFetch<CompanySettings>("/company-settings/", { next: { revalidate: 3600 } });
}
