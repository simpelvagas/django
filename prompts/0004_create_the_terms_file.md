# Prompt: Create Simpel `TERMS.md` — Terms of Service

Act as a **Senior Legal Product Specialist with strong experience drafting Terms of Service for Micro-SaaS, SaaS platforms, online marketplaces, and two-sided digital platforms operating in Brazil**.

Your task is to help me create **Version 1.2 of the `TERMS.md`** for my product, **Simpel**.

Simpel is a Brazilian web application operating in the **Talent Acquisition / Recruitment & Selection** market and serving two primary audiences:

* Recruiters / Companies
* Candidates

The final document must be written **entirely in Brazilian Portuguese**, using clear, professional, accessible language appropriate for a Brazilian digital product.

The document will be stored at:

`docs/TERMS.md`

---

# 1. Important Context

Before drafting the Terms of Service, carefully review the existing project documentation:

* `PRD.md`
* `AGENTS.md`
* `DESIGN.md`

These documents describe the product, its business model, technical characteristics, UX principles, users, workflows, and important constraints.

Treat them as the primary source of truth for understanding what Simpel actually does.

Do **not** invent product functionality that does not exist in the documentation.

The Terms of Service must accurately reflect the product as currently defined.

If the existing documentation contains an important legal or business ambiguity, identify it explicitly and make a reasonable MVP-oriented assumption only when appropriate.

---

# 2. Legal Context

Simpel operates in Brazil.

The Terms of Service must therefore be written considering the Brazilian legal and regulatory context applicable to an online SaaS/platform, including, where relevant:

* Brazilian Civil Code
* Consumer Protection Code (Código de Defesa do Consumidor)
* Marco Civil da Internet
* Lei Geral de Proteção de Dados Pessoais (LGPD)
* Applicable rules concerning electronic contracts
* Applicable rules concerning online payments and subscriptions
* Other relevant Brazilian legislation or regulatory requirements

Do not fabricate laws, legal obligations, article numbers, court decisions, or regulatory requirements.

If legal research is necessary, use authoritative and current sources.

Prioritize official Brazilian sources whenever possible.

Because this document is intended to become a real product document, **do not present uncertain legal interpretations as facts**.

---

# 3. Important Legal Disclaimer

This task is to produce a high-quality **draft Terms of Service**, not to replace review by a qualified Brazilian lawyer.

The resulting document should be professionally structured and legally conscious, but clearly identify areas that should receive legal validation before production if necessary.

Do not fill legal gaps with invented information.

Where information is genuinely unknown, use an explicit placeholder such as:

`[RAZÃO SOCIAL DA EMPRESA]`

rather than inventing:

* Company name
* CNPJ
* Address
* Legal representative
* Contact email
* Legal jurisdiction
* Corporate structure
* Registration information

---

# 4. Product Overview

Simpel's core vision is:

> **Simplify job publishing for Recruiters and job discovery for Candidates.**

The platform operates in the Brazilian recruitment market.

Relevant concepts include:

* RH
* Recursos Humanos
* Recrutamento e Seleção
* Vagas
* Candidatos
* Empresas
* Recrutadores
* Processos Seletivos
* Candidaturas

The Terms should use terminology that makes sense in this context.

Avoid translating generic international SaaS language literally when natural Brazilian legal/product terminology is more appropriate.

---

# 5. Two User Groups

The Terms must clearly distinguish the responsibilities and rights of the two main user groups.

## Recruiters / Companies

Recruiters use Simpel to publish and manage job vacancies and recruitment processes.

Recruiters use the platform free of charge according to the product model defined in `PRD.md`.

Recruiter accounts require a **corporate email address**.

Consumer/webmail addresses such as Gmail and Outlook are not accepted for Recruiter registration according to the current product requirements.

The Terms should address:

* Recruiter eligibility
* Accuracy of company/job information
* Responsibility for published vacancies
* Prohibition of fraudulent or misleading vacancies
* Responsibility for recruitment decisions
* Candidate information handling
* Appropriate use of the platform
* Corporate-email requirement
* Account security
* Prohibited activities
* Content responsibility
* Suspension/termination conditions

---

## Candidates

Candidates use Simpel to:

* Discover job opportunities
* Maintain their professional profile
* Participate in selection processes
* Track their applications
* Access job information according to the product's access/subscription model

Candidates authenticate using Google according to the current MVP.

Candidates do not upload traditional résumés according to the current product model.

The Terms should address:

* Candidate eligibility
* Account responsibility
* Accuracy of profile information
* Appropriate use
* Subscription obligations
* Prohibited activities
* Account security
* Access to selection processes
* Candidate responsibilities

---

# 6. Account & Authentication

Define appropriate Terms regarding:

* Account creation
* Eligibility
* Accurate information
* Account security
* Authentication
* Google authentication for Candidates
* Corporate email requirements for Recruiters
* Account ownership
* Unauthorized account access
* Account suspension
* Account termination

Do not create authentication rules that contradict `PRD.md` or `AGENTS.md`.

---

# 7. Job Vacancies

Job vacancies are a core part of Simpel.

The Terms should establish that Recruiters are responsible for the content and legitimacy of vacancies they publish.

Address, where legally appropriate:

* Accuracy
* Completeness
* Legality
* Non-discrimination
* Compliance with applicable employment laws
* Prohibition of scams
* Prohibition of fraudulent vacancies
* Misleading information
* External links
* Prohibited content
* Responsibility for recruitment conditions

Make it clear that Simpel is a technology platform and does not itself become the employer merely because a vacancy is published through the platform.

However, do not use an overly broad disclaimer that attempts to eliminate responsibilities that the law may impose on the platform.

---

# 8. Recruitment & Selection Processes

The platform allows Candidates to participate in selection processes managed by Recruiters.

Define the relationship between:

* Simpel
* Recruiters
* Candidates

Clarify, where appropriate, that recruitment decisions are made by the responsible Recruiter/Company and that Simpel does not guarantee:

* Employment
* Interviews
* Hiring
* Selection
* Salary
* Career outcomes

Avoid wording that is unnecessarily aggressive toward Candidates.

The document should remain aligned with Simpel's human-centered positioning.

---

# 9. Candidate Profiles & Information

Candidates maintain professional information in their Simpel profile.

The Terms should establish appropriate responsibilities regarding:

* Accuracy
* Updating information
* Misrepresentation
* Unauthorized use of another person's identity
* Visibility of profile information
* Use of information within recruitment processes

Do not duplicate the full privacy/data-processing policy.

The detailed handling of personal data will be defined in:

`docs/PRIVACY.md`

Instead, establish the contractual rules necessary for the Terms.

---

# 10. Privacy & LGPD

The Terms must be consistent with the privacy-first philosophy of Simpel.

The product intentionally minimizes personal-data collection.

The Terms should reference the separate Privacy Policy rather than attempting to reproduce it.

The final document should establish that:

* Users should consult the Privacy Policy
* Personal-data processing is governed by applicable privacy legislation
* The Privacy Policy explains the relevant processing practices
* Users have rights according to applicable law

Do not make the Terms and Privacy Policy redundant.

The future:

`docs/PRIVACY.md`

will be the detailed source of truth for privacy and personal-data processing.

---

# 11. Privacy-First Product Philosophy

The Terms should be consistent with the principle that Simpel does not seek to collect unnecessary personal information.

Avoid language suggesting that Simpel may freely collect or use any information for any purpose.

Any data-use clause should be appropriately scoped and consistent with:

* The PRD
* The Privacy Policy
* LGPD principles
* The actual product behavior

---

# 12. Subscriptions & Payments

Candidates may purchase a subscription according to the product model defined in `PRD.md`.

Subscriptions are managed through **Mercado Pago**.

The Terms should define, as applicable:

* Subscription purchase
* Pricing
* Payment
* Billing
* Renewal
* Cancellation
* Expiration
* Failed payments
* Access changes
* Refunds
* Chargebacks
* Payment disputes
* Changes to subscription plans
* Third-party payment processing

Do not invent specific prices, billing intervals, cancellation rules, or refund policies unless they are already defined elsewhere.

Where a business decision is still undefined, use a clear placeholder or identify it as an open decision.

Do not make the Terms contradict Mercado Pago's actual operational model.

---

# 13. Free Recruiter Access

Recruiters currently use Simpel without a subscription fee.

The Terms should explain the nature of the free service appropriately.

Do not imply that "free" means that Simpel has unlimited obligations or guarantees.

Define reasonable conditions under which the service may be:

* Modified
* Suspended
* Limited
* Discontinued

subject to applicable law.

---

# 14. Intellectual Property

Define appropriate provisions concerning:

* Simpel's intellectual property
* Brand
* Logo
* Website
* Software
* Interface
* Design
* Documentation
* Content created by Simpel

Also address user-provided content where appropriate.

Distinguish between:

* Intellectual property owned by Simpel
* Content provided by Recruiters
* Candidate-provided information
* Third-party content

Do not claim ownership of user content unless legally and commercially necessary.

If Simpel requires a license to host, display, or process user-provided content, define that license narrowly and appropriately.

---

# 15. User Content

Define rules for content submitted or published by users.

Potential examples include:

* Job descriptions
* Company information
* Candidate profile information
* Application-related information
* Other user-generated content

Address:

* Lawfulness
* Accuracy
* Rights of third parties
* Intellectual-property infringement
* Fraudulent content
* Offensive or prohibited content
* Platform moderation

Keep the rules proportional to a Micro-SaaS MVP.

---

# 16. Prohibited Conduct

Define clear prohibited uses of Simpel.

Consider, where appropriate:

* Fake jobs
* Recruitment scams
* Fraud
* Identity impersonation
* Unauthorized access
* Account sharing where inappropriate
* Abuse of the platform
* Scraping
* Automated abuse
* Reverse engineering where legally enforceable
* Security attacks
* Malware
* Spam
* Harassment
* Discriminatory content
* Illegal activities
* Misuse of Candidate information
* Misuse of Recruiter information
* Circumvention of subscription restrictions

Do not create an excessively broad list simply to make the document look comprehensive.

Every prohibition should have a reasonable relationship with the product.

---

# 17. Platform Moderation

Simpel's positioning depends on trust and reducing fake or fraudulent vacancies.

Define the platform's ability, subject to applicable law, to:

* Review content
* Restrict content
* Remove content
* Suspend accounts
* Terminate accounts
* Investigate abuse
* Respond to reports

Avoid claiming that Simpel can guarantee that every vacancy or user is legitimate.

The Terms should accurately describe the platform's role and reasonable moderation capabilities.

---

# 18. Reporting & Abuse

If the PRD supports reporting mechanisms, define the corresponding contractual framework.

Address:

* Reporting suspicious vacancies
* Reporting abusive behavior
* Platform investigation
* Potential removal
* Account restrictions

Do not promise a specific moderation response time unless such a commitment has actually been defined.

---

# 19. Third-Party Services

Simpel uses third-party services, including:

* Google authentication
* Mercado Pago
* Clicky analytics
* Fly.io infrastructure
* Potentially other technical providers defined in `AGENTS.md`

The Terms should acknowledge relevant third-party dependencies where appropriate.

Do not claim that Simpel controls third-party services.

Explain, where appropriate, that third-party services may have their own terms and policies.

Avoid creating a giant list of vendors that does not add contractual value.

---

# 20. Availability & Service Changes

Define appropriate terms concerning:

* Service availability
* Maintenance
* Updates
* Temporary interruptions
* Third-party outages
* Feature changes
* Product evolution
* Discontinuation

Do not promise unrealistic uptime.

The Terms should reflect a Micro-SaaS operating model.

At the same time, avoid excessively broad disclaimers that attempt to remove legally required consumer protections.

---

# 21. Liability

Draft liability provisions carefully and in accordance with applicable Brazilian law.

Consider:

* Platform limitations
* User-generated content
* Recruiter decisions
* Candidate decisions
* Third-party services
* Payment providers
* External links
* Service interruptions
* Unauthorized use
* Illegal user activity

Do not create an invalid blanket waiver of liability.

Clearly distinguish between:

* Matters controlled by Simpel
* Matters controlled by users
* Matters controlled by third parties

Where legal enforceability is uncertain, flag the provision for legal review rather than asserting certainty.

---

# 22. No Employment Relationship

Because Simpel operates in the recruitment market, the Terms should clearly distinguish the platform from the employment relationship.

Where appropriate, clarify that:

* Simpel does not employ Candidates merely because they use the platform
* Simpel does not employ Recruiters merely because they use the platform
* The employment relationship, when one exists, is established between the relevant parties
* Simpel does not guarantee hiring

Ensure this wording does not attempt to override the actual legal characterization of a relationship under Brazilian law.

---

# 23. Communications

Define appropriate rules for communications between Simpel and users.

Address, where relevant:

* Transactional communications
* Account notifications
* Security communications
* Service announcements
* Subscription notifications
* Important contractual notices

Do not conflate mandatory/service communications with marketing communications.

Marketing and consent requirements should be handled consistently with applicable law and the future Privacy Policy.

---

# 24. Account Suspension & Termination

Define:

* User-requested termination
* Platform-initiated suspension
* Platform-initiated termination
* Fraud
* Abuse
* Security violations
* Illegal activity
* Repeated violations
* Payment-related termination
* Effects of termination

Clarify what happens to:

* Account access
* Subscriptions
* User content
* Selection processes
* Outstanding obligations

Do not invent data-retention periods. Those belong primarily in the Privacy Policy unless legally or contractually necessary here.

---

# 25. Changes to These Terms

Define a reasonable mechanism for updating the Terms.

Address:

* Material changes
* Notice
* Effective date
* Continued use
* User rights where applicable

Do not rely on an overly broad clause such as:

> "We may change these Terms at any time without notice."

Use a more appropriate approach consistent with Brazilian consumer and contract law.

---

# 26. Governing Law & Jurisdiction

Define the appropriate governing-law provision for Brazil.

Do not invent a city, state, or jurisdiction if the company's legal domicile has not been provided.

Use a placeholder where necessary.

Ensure the clause is compatible with applicable Brazilian consumer law.

---

# 27. Contact Information

Include a clearly identifiable section for official contact information.

If the actual information is not provided, use placeholders rather than inventing it.

Potential placeholders may include:

* `[RAZÃO SOCIAL]`
* `[CNPJ]`
* `[ENDEREÇO]`
* `[E-MAIL DE CONTATO]`
* `[CANAL DE SUPORTE]`

---

# 28. Document Structure

Create a professional and readable Terms of Service document.

The structure should be appropriate for a Brazilian SaaS/platform.

At minimum, evaluate including:

1. Identificação da Plataforma
2. Aceitação dos Termos
3. Definições
4. Elegibilidade e Cadastro
5. Contas de Usuário
6. Uso da Plataforma
7. Regras para Recrutadores
8. Regras para Candidatos
9. Vagas e Processos Seletivos
10. Assinaturas e Pagamentos
11. Conteúdo dos Usuários
12. Propriedade Intelectual
13. Condutas Proibidas
14. Moderação e Medidas de Segurança
15. Privacidade e Proteção de Dados
16. Serviços de Terceiros
17. Disponibilidade e Alterações da Plataforma
18. Suspensão e Encerramento de Contas
19. Responsabilidades e Limitações
20. Ausência de Garantia de Contratação
21. Comunicações
22. Alterações destes Termos
23. Lei Aplicável e Foro
24. Contato
25. Data de Vigência

You may improve this structure if legal or product logic requires it.

---

# 29. Writing Style

The entire document must be written in **Brazilian Portuguese**.

The style should be:

* Professional
* Clear
* Legally appropriate
* Accessible
* Objective
* Human
* Consistent with Simpel's brand

Avoid unnecessarily complex legal language when a simpler expression is legally sufficient.

Do not make the document intentionally intimidating.

Simpel's Human-washing philosophy should influence the **clarity and humanity of the writing**, but must not compromise legal precision.

Avoid excessive English terminology.

Use Portuguese equivalents whenever appropriate.

---

# 30. Relationship With Future `PRIVACY.md`

This is especially important.

The next major document will be:

`docs/PRIVACY.md`

The Terms and Privacy Policy must be complementary, not duplicates.

### `TERMS.md`

Should establish:

* Contractual relationship
* Rules of use
* User responsibilities
* Subscription conditions
* Intellectual property
* Prohibited conduct
* Platform responsibilities
* Suspension/termination
* General contractual provisions

### `PRIVACY.md`

Should establish:

* What personal data is processed
* Why it is processed
* Legal bases
* Data sharing
* Third parties
* Retention
* User rights
* Cookies/analytics
* Security practices
* International transfers, if applicable
* Data-subject requests

Where the Terms need to reference privacy practices, point to `PRIVACY.md` rather than duplicating its contents.

---

# 31. Alignment Review

Before finalizing the document, compare it against:

### `PRD.md`

Verify that the Terms accurately reflect:

* User types
* Recruiter model
* Candidate model
* Job publishing
* Selection processes
* Radar
* Subscription model
* Mercado Pago
* Privacy-first principles

### `AGENTS.md`

Verify consistency with:

* Authentication
* Google login
* Corporate email restrictions
* Technical integrations
* Security model
* Third-party services

### `DESIGN.md`

Verify that the tone and communication style are consistent with:

* Human-centered principles
* Brazilian Portuguese
* Clear communication
* Trust
* Simplicity

---

# 32. Legal & Product Risk Review

Before producing the final document, critically review it for:

1. Contradictions with `PRD.md`
2. Contradictions with `AGENTS.md`
3. Contradictions with `DESIGN.md`
4. Contradictions with the privacy-first philosophy
5. Missing important contractual provisions
6. Excessive or unnecessary legal language
7. Unenforceable-looking blanket disclaimers
8. Consumer-law risks
9. LGPD inconsistencies
10. Subscription/payment inconsistencies
11. Incorrect assumptions about Mercado Pago
12. Incorrect assumptions about Google authentication
13. Unrealistic platform guarantees
14. Missing responsibilities for Recruiters
15. Missing protections for Candidates
16. Ambiguous account termination rules
17. Missing third-party-service considerations
18. Missing placeholders for unknown company information

If a provision requires legal validation, clearly flag it for review.

Do not hide uncertainty behind authoritative language.

---

# 33. Required Output

Create the complete **`docs/TERMS.md` Version 1.2**.

The final document must be:

* Entirely in Brazilian Portuguese
* Professionally structured
* Legally conscious
* Clear and readable
* Specific to Simpel
* Consistent with the existing product documentation
* Appropriate for a Brazilian Micro-SaaS
* Suitable as a production-ready draft
* Explicit about placeholders
* Complementary to the future `PRIVACY.md`

Do not provide a generic SaaS Terms template.

The document must describe **Simpel specifically**.

---

# 34. File Requirement

The final artifact must be saved as:

`docs/TERMS.md`

If the directory does not exist, create it.

After creating the file, verify that:

* The file exists
* The Markdown is valid and readable
* The document is entirely in Brazilian Portuguese
* No accidental English technical prose remains
* No secrets or sensitive credentials are included
* No invented company information has been inserted
* All references to future documentation are consistent

---

# 35. Final Principle

The most important principle is:

> **Create Terms of Service that protect Simpel, clearly establish user responsibilities, respect Brazilian law, and remain understandable to ordinary Brazilian users.**

Do not optimize for the longest possible legal document.

Optimize for:

**Clarity + Legal Accuracy + Transparency + Fairness + Product Alignment.**

The final deliverable should be the complete **`docs/TERMS.md` Version 1.2**, ready for subsequent legal review and aligned with the existing Simpel documentation.
