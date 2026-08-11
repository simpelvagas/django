# Prompt: Create the Simpel `PRD.md` — Product Requirements Document

Act as a **senior Product Expert and Micro-SaaS product strategist** with proven experience designing, validating, and launching successful SaaS products, especially marketplaces, recruitment platforms, and two-sided products.

Your task is to help me define **Version 1.0 of the `PRD.md`** for my product, **Simpel**.

Do not simply reorganize the information below. **Critically evaluate it, identify ambiguities, inconsistencies, risks, missing requirements, and potentially weak assumptions, and then produce a coherent, objective, implementation-oriented PRD.** Where a product decision is not sufficiently defined, make a reasonable MVP-oriented assumption and explicitly identify it as an assumption rather than inventing unnecessary complexity.

---

## 1. Product Overview

**Product name:** Simpel
**Domain:** `simpelvagas.com`
**Market:** Brazil
**Frontend language:** Brazilian Portuguese
**Code, technical documentation, and AI prompts:** English

Simpel is a web application for the **Talent Acquisition / Recruitment & Selection** market in Brazil.

The platform serves two primary user types:

1. **Recruiters / Companies**
2. **Candidates / Job Seekers**

The Brazilian recruitment context should be reflected throughout the product. Relevant concepts and terminology include:

* RH (Recursos Humanos)
* Recrutamento e Seleção
* Vagas
* Candidatos
* Processo Seletivo
* Empresas
* Recrutadores
* Perfil
* Etapas do processo seletivo

The product's interface should use natural Brazilian Portuguese rather than literal translations from English.

---

## 2. Product Vision

The central vision of Simpel is:

> **Simplify job publishing for Recruiters and job discovery for Candidates.**

The product should remove unnecessary complexity from both sides of the recruitment process.

Simpel should feel:

* Simple
* Human
* Welcoming
* Objective
* Trustworthy
* Fast
* Easy to understand
* Privacy-conscious

The product should avoid the feeling of a traditional, bureaucratic HR system.

---

## 3. Product Philosophy

Simpel follows a **privacy-first** philosophy.

The product should intentionally minimize the collection of personal data.

Do not introduce unnecessary personal-data collection merely because it is common in recruitment platforms.

At the same time, the PRD should distinguish between:

* Data that is genuinely necessary for the MVP
* Data that is useful but optional
* Data that should explicitly NOT be collected

If any requirement conflicts with the privacy-first principle, identify the conflict and propose the simplest MVP-compatible solution.

---

## 4. Recruiter Experience

Recruiters should be able to use Simpel **for free**.

Recruiters should be able to:

* Create an account
* Publish job vacancies
* Manage their published vacancies
* Manage candidates associated with each vacancy
* Follow the recruitment/selective process
* Access a centralized dashboard/panel

Recruiters must register using a **corporate email address**.

Common consumer/webmail domains such as Gmail and Outlook should not be accepted for Recruiter registration.

The purpose of this restriction is to reduce fraudulent or fake job postings and increase trust in the platform.

The PRD should define this requirement clearly, including:

* Corporate-email validation
* What happens when a blocked email domain is used
* Whether domain verification is required
* How the system should handle edge cases
* Whether this mechanism alone is sufficient for the MVP's anti-fraud strategy

Do not over-engineer company verification unless it is justified for the MVP.

---

## 5. Candidate Experience

Candidates should be able to discover and participate in job opportunities through Simpel.

For the MVP:

* Candidates register and log in using **Google authentication**
* Candidates do not upload résumés
* Candidate information is entered directly into their Simpel profile
* The profile should behave conceptually like a lightweight professional profile, similar to the information model users may recognize from LinkedIn
* Candidates should be able to manage their participation in recruitment processes

The Candidate experience should prioritize **job discovery and understanding the opportunity**, rather than forcing users through lengthy forms or traditional résumé-upload workflows.

---

## 6. Candidate Subscription Model

Candidates will have access to a paid subscription.

The subscription should be:

* Low-cost
* Simple to understand
* Focused on providing additional value around job opportunities

The current business hypothesis is that Candidates pay for **early and expanded access to job details**.

The PRD should carefully define this concept.

In particular, analyze and clarify:

* What "early access" means
* What "expanded job details" means
* Which job information is available to free users
* Which information requires an active subscription
* When information becomes publicly available
* What happens when a subscription expires
* Whether Candidates can still participate in applications after expiration
* What the minimum viable subscription model should be

Do not invent unnecessary pricing tiers unless they are justified.

All subscriptions and payments will be managed through **Mercado Pago**.

The PRD should define the required product-level integration behavior without turning the PRD into an implementation guide.

---

## 7. The "Radar" Concept

Both user types should have a central workspace called **Radar**.

Radar is the main dashboard where users manage their activities on Simpel.

### Recruiter Radar

Recruiters should be able to:

* See and manage their vacancies
* Open a vacancy and see its associated candidates
* Manage candidates throughout the recruitment process
* Understand the current status of each selection process
* Perform the essential actions required to manage their vacancies

### Candidate Radar

Candidates should be able to:

* See vacancies they are participating in
* Track their participation in each selection process
* Understand the current status of their applications
* Access relevant information and actions related to each process

The PRD should define the conceptual information architecture and the core workflows for both Radars.

Avoid adding unnecessary dashboard widgets, metrics, analytics, or administrative features unless they provide clear MVP value.

---

## 8. UX and UI Principles

The frontend should be:

* Simple
* Responsive
* Accessible
* Fast
* Objective
* Form-oriented
* Easy to scan
* Mobile-friendly

Forms should collect only information that is actually necessary.

The language should be:

* Human
* Welcoming
* Clear
* Concise
* Non-bureaucratic
* Appropriate for Brazilian Portuguese

Avoid corporate jargon wherever a simpler expression is possible.

---

## 9. Design Direction

Simpel should follow principles inspired by **"human-washing"**.

Interpret this concept carefully and translate it into concrete product/design principles rather than treating it as a visual style keyword.

The interface should communicate that there are real people behind the recruitment process.

However, the design should remain professional and trustworthy rather than becoming childish, overly playful, or visually distracting.

The PRD should establish the product-level UX principles that will later be expanded in a dedicated `DESIGN.md`.

Do not attempt to fully define the visual design system in the PRD.

---

## 10. MVP Philosophy

Simpel is a **Micro-SaaS MVP**.

Prioritize:

* A small and coherent feature set
* Clear user journeys
* Low operational complexity
* Low development complexity
* Strong product differentiation
* Privacy
* Trust
* A fast path to validating the core business hypothesis

Avoid:

* Enterprise-level features
* Complex analytics
* Unnecessary integrations
* Excessive customization
* Features that do not directly support the core value proposition
* Premature scalability requirements
* Features that belong in future product phases

When proposing a requirement, explain its MVP relevance when it is not obvious.

---

## 11. Important Product Questions to Resolve

As part of creating the PRD, critically analyze the following areas and make explicit MVP decisions or assumptions where necessary:

### Recruiters

* How does a Recruiter create and manage a vacancy?
* What minimum information is required to publish a vacancy?
* Can a Recruiter edit a published vacancy?
* What happens when a vacancy is closed?
* How are candidates associated with a vacancy?
* What recruitment stages/statuses exist in the MVP?
* Who controls those stages?
* What actions can Recruiters perform on candidates?

### Candidates

* What information is required in the Candidate profile?
* What information is optional?
* What information is visible to Recruiters?
* When does a Candidate become associated with a selection process?
* What can Candidates see before applying?
* What can Candidates see after applying?
* What happens when a selection process changes status?

### Job Discovery

* How are vacancies discovered?
* What search/filter capabilities are necessary for the MVP?
* What information should appear on a vacancy card?
* What information should appear on the vacancy detail page?
* How does the subscription affect visibility?

### Subscription

* What exactly is gated?
* What is free?
* What requires payment?
* How does Mercado Pago fit into the user journey?
* What happens after payment confirmation?
* What happens when payment fails?
* What happens when a subscription expires or is canceled?

### Trust & Safety

The platform's positioning depends partly on reducing fake or low-quality job postings.

Define MVP-level mechanisms for:

* Corporate email validation
* Recruiter identity/company trust signals
* Fake-job prevention
* Reporting suspicious vacancies
* Basic moderation
* Abuse prevention

Do not assume that corporate-email validation alone solves the trust problem.

### Privacy

Define the minimum data required to operate the MVP.

Explicitly identify data that Simpel should avoid collecting.

The PRD should also identify privacy-sensitive product decisions that will need to be addressed later in `PRIVACY.md` and `TERMS.md`.

Do not attempt to write the legal documents inside this PRD.

---

## 12. Scope Boundaries

The PRD should clearly distinguish:

* **MVP / Version 1**
* **Future opportunities**
* **Explicitly out of scope**

Do not silently expand the MVP.

If an idea is valuable but not necessary for Version 1, place it in a future/out-of-scope section instead of incorporating it into the core requirements.

---

## 13. Technical-Level Expectations

This is primarily a **product requirements document**, not a technical architecture document.

Therefore:

* Define what the system must do
* Define user behavior and system behavior
* Define important business rules
* Define states and workflows
* Define acceptance criteria where useful
* Define important edge cases

But avoid unnecessarily prescribing:

* Frameworks
* Libraries
* Database technologies
* Infrastructure
* Deployment architecture
* Specific implementation patterns

Those decisions can be defined in subsequent technical documentation.

---

## 14. Expected `PRD.md` Structure

Create a professional, maintainable Markdown document.

You may improve the structure below if a better product-documentation structure is appropriate, but the final PRD should cover at least:

1. Product Overview
2. Vision & Product Principles
3. Problem Statement
4. Target Users / Personas
5. Value Proposition
6. Business Model
7. MVP Goals
8. Scope
9. User Roles & Permissions
10. Core User Journeys
11. Functional Requirements
12. Recruiter Experience
13. Candidate Experience
14. Job Discovery
15. Applications / Selection Processes
16. Radar
17. Subscription & Payments
18. Trust & Safety
19. Privacy & Data Minimization
20. UX Requirements
21. Non-Functional Requirements
22. Business Rules
23. Edge Cases
24. MVP Acceptance Criteria
25. Out of Scope
26. Future Opportunities
27. Product Risks & Open Questions
28. Assumptions

Use clear requirement identifiers where useful, for example:

* `FR-001` — Functional Requirement
* `BR-001` — Business Rule
* `NFR-001` — Non-Functional Requirement
* `AC-001` — Acceptance Criterion

Keep the identifiers stable and easy to reference from future documents.

---

## 15. Relationship With Future Documentation

This PRD is **Version 1.0** of the product definition.

Later, we will create additional documents such as:

* `AGENTS.md`
* `DESIGN.md`
* `TERMS.md`
* `PRIVACY.md`
* Other product, technical, and operational documentation

Therefore, the PRD should establish the **product truth** without duplicating the detailed responsibilities of those future documents.

Clearly identify where another document should become the source of truth later.

For example:

* Product requirements → `PRD.md`
* Agent/development instructions → `AGENTS.md`
* Visual/UX system → `DESIGN.md`
* Legal terms → `TERMS.md`
* Privacy/data policy → `PRIVACY.md`

---

## 16. Quality Standard

The final document should be:

* Objective
* Specific
* Internally consistent
* Realistic for a Micro-SaaS MVP
* Product-oriented
* Implementation-friendly
* Easy for developers and AI coding agents to understand
* Easy to evolve
* Explicit about assumptions
* Explicit about out-of-scope decisions
* Focused on measurable user value

Avoid vague statements such as:

> "The platform should provide a great experience."

Prefer requirements that can be understood and validated, such as:

> "A Candidate must be able to view all active selection processes in which they are participating from the Radar."

---

## 17. Most Important Instruction

**Do not treat my initial ideas as unquestionable requirements.**

Act as a Product Expert.

Challenge assumptions when appropriate, identify contradictions, simplify where possible, and protect the MVP from unnecessary complexity.

However, do not redesign Simpel into a different product.

Preserve the core vision:

> **Simpel makes recruitment simpler by making job publishing simpler for Recruiters and job discovery simpler for Candidates.**

The final output should be the complete **`PRD.md` Version 1.0**, ready to be saved as a Markdown file and used as the product's primary source of truth.
