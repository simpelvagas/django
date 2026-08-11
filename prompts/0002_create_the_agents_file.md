# Prompt: Create the Simpel `AGENTS.md` — Software Architecture & Development Guidelines

Act as a **Senior Software Architect and Micro-SaaS Engineering Expert** with strong experience designing, developing, securing, and deploying production-grade SaaS applications.

Your task is to help me define **Version 1.2 of the ****`AGENTS.md`** file for my product, **Simpel**.

I am providing the project's current `PRD.md` as an attachment. Treat it as the **primary source of truth for product requirements**.

Your responsibility is to translate those product requirements into a **clear, practical, maintainable, and implementation-oriented set of rules and guidelines for developers and AI coding agents working on the codebase**.

Do not simply summarize the PRD.

Critically evaluate the technical implications of the product requirements, identify architectural risks or inconsistencies, and establish sensible engineering conventions for a small but production-ready Micro-SaaS.

---

# 1. Product Context

The product is **Simpel**, a Brazilian Talent Acquisition / Recruitment & Selection web application.

The product serves:

* Recruiters / Companies
* Candidates

The core product vision and business requirements are defined in the attached `PRD.md`.

The product is intended to be a **simple, privacy-first Micro-SaaS**, so the architecture must favor:

* Simplicity
* Maintainability
* Security
* Reliability
* Clear separation of responsibilities
* Low operational complexity
* Fast development
* Easy onboarding
* Long-term evolvability

Do not introduce enterprise-level architectural complexity without a clear reason.

---

# 2. Technology Stack

The application will use:

* **Python 3.14**
* **Django 5.2.17**
* **Bootstrap 5.3.8**
* **PostgreSQL 18.4**
* **GitHub** for source control
* **Fly.io** for production deployment
* **Mercado Pago** for subscriptions and payments
* **Clicky** for basic analytics

Development takes place on:

* **Windows**
* **No WSL**

Production runs in:

* **Fly.io**

Before defining detailed rules, evaluate whether these technologies and versions are compatible and appropriate together.

If you identify a compatibility concern, lifecycle concern, security concern, or architectural concern, explicitly call it out and recommend the safest reasonable alternative or mitigation.

Do not change the stack arbitrarily.

---

# 3. Environment Strategy

The project intentionally has only **two environments**:

### DEV

Developer's local Windows machine.

### PRD

Production environment running on Fly.io.

There is no dedicated staging environment at this stage.

The architecture and configuration must clearly separate these environments.

Define conventions for:

* Django settings
* Environment variables
* Secrets
* Database configuration
* Debug mode
* Allowed hosts
* CSRF configuration
* Security settings
* Logging
* Static files
* Media files, if applicable
* Third-party integrations
* Analytics
* Payment configuration

Do not assume that development and production can safely share configuration.

Sensitive configuration must never be committed to Git.

---

# 4. Architecture Principles

The codebase must follow these principles:

* **Clean Code**
* **Clean Architecture**
* **SOLID**
* **KISS**
* **DRY**
* **YAGNI**

However, these principles must be applied **pragmatically**.

Do not create unnecessary abstractions merely to demonstrate architectural patterns.

For example:

* Do not introduce interfaces where Django's existing abstractions are sufficient.
* Do not create repositories/services/factories without a concrete reason.
* Do not create layers that only add indirection.
* Do not prematurely generalize code.
* Do not introduce complex dependency injection frameworks unless genuinely necessary.

The preferred architecture should be the **simplest architecture that provides appropriate separation of concerns, testability, security, and maintainability**.

Explain how these principles should specifically be applied in a Django application.

---

# 5. Django Architecture

Define clear architectural conventions for the Django project.

The `AGENTS.md` should establish rules for:

* Project structure
* Django apps
* Models
* Views
* Forms
* Templates
* URLs
* Services / use cases, when appropriate
* Selectors / query logic, when appropriate
* Utilities
* Management commands
* Signals
* Middleware
* Authentication
* Authorization
* Validation
* Business rules
* External integrations
* Background processing, if eventually required
* Tests

Clearly define **where business logic belongs**.

Avoid the common Django anti-pattern of placing excessive business logic inside:

* Views
* Models
* Templates
* Forms

At the same time, do not force every trivial operation into a service layer.

The architecture should make it obvious where a developer or AI agent should implement a new piece of functionality.

---

# 6. Project Structure

Define a recommended project directory structure suitable for Simpel.

The structure should support:

* Django's conventions
* Clean Architecture principles
* Multiple domain areas
* Third-party integrations
* Environment-specific settings
* Tests
* Static assets
* Templates
* Management commands
* Future growth

The structure should remain appropriate for a Micro-SaaS.

Avoid over-engineering the directory tree.

Explain the responsibility of important directories/modules.

---

# 7. Domain-Oriented Organization

Based on the attached `PRD.md`, identify the main product/domain areas that should become Django applications or clearly separated modules.

Potential areas may include concepts such as:

* Accounts / Authentication
* Recruiters
* Candidates
* Companies
* Jobs / Vacancies
* Applications / Selection Processes
* Radar
* Subscriptions
* Payments
* Analytics

Do not blindly create one Django app for every noun in the PRD.

Instead, determine sensible boundaries based on:

* Cohesion
* Coupling
* Business ownership
* Change frequency
* Testability
* Simplicity

Explain the rationale for the proposed boundaries.

---

# 8. Authentication & Authorization

The PRD defines different user types and authentication requirements.

The architecture must clearly distinguish:

* Authentication
* Authorization
* User roles
* Permissions
* Ownership

Candidates use Google authentication.

Recruiters must use corporate email addresses.

Define architectural rules for:

* Django user model
* Custom user model, if appropriate
* Authentication providers
* Social authentication
* Corporate-email validation
* Role assignment
* Permission checks
* Object-level access control
* Preventing horizontal privilege escalation
* Preventing users from accessing another user's data

Security-sensitive authorization must be enforced **server-side**.

Never rely solely on frontend controls.

---

# 9. Privacy-First Architecture

The product follows a privacy-first philosophy.

The architecture must support **data minimization**.

Define rules for:

* What types of personal data may be stored
* Avoiding unnecessary data
* Sensitive data handling
* Database access
* Logging
* Error reporting
* Analytics
* Third-party services
* Data retention
* Deletion
* Export, where appropriate

Do not invent legal requirements.

The detailed legal/privacy policies will later be defined in:

* `PRIVACY.md`
* `TERMS.md`

The `AGENTS.md` should instead define **engineering rules that make those future policies enforceable**.

---

# 10. Security Requirements

Security is a first-class requirement.

The source code will be hosted on GitHub, so special attention must be given to preventing accidental exposure of sensitive information.

Define concrete rules for preventing leaks of:

* API keys
* Mercado Pago credentials
* Database credentials
* Django `SECRET_KEY`
* OAuth credentials
* Access tokens
* Webhook secrets
* Encryption keys
* Production configuration
* Personal data
* Other secrets

The `AGENTS.md` must explicitly prohibit committing secrets to Git.

Define appropriate practices involving:

* `.gitignore`
* Environment variables
* `.env` files
* `.env.example`
* Secret scanning
* Pre-commit checks, if appropriate
* GitHub security features
* Dependency scanning
* Credential rotation
* Production secrets

Consider recommending automated checks that can prevent a developer or AI agent from accidentally committing secrets.

The security workflow should be realistic for a solo/small-team Micro-SaaS and should not introduce unnecessary tooling.

Also define secure practices for:

* SQL injection prevention
* XSS
* CSRF
* Authentication
* Authorization
* Session security
* Secure cookies
* Webhooks
* Open redirects
* SSRF
* Rate limiting / abuse prevention where relevant
* Security headers
* Production HTTPS
* Error handling

Use Django's built-in security mechanisms whenever possible.

---

# 11. Mercado Pago Integration

Mercado Pago will manage Candidate subscriptions and payments.

Define the recommended architectural boundary for the Mercado Pago integration.

The integration should be isolated from the core domain logic.

Define conventions for:

* Credentials
* Configuration
* SDK/API usage
* Payment creation
* Subscription lifecycle
* Payment status
* Webhooks
* Webhook validation
* Idempotency
* Retries
* Failure handling
* Synchronization between Mercado Pago and Simpel
* Local subscription state
* Cancellation
* Expiration
* Refunds, if applicable
* Development vs production credentials

The architecture should ensure that the rest of the application does not become tightly coupled to Mercado Pago's API.

Prefer an integration/service boundary that allows the payment provider to be changed in the future without rewriting the entire subscription domain.

Do not implement a full payment abstraction framework if it is unnecessary for the MVP.

---

# 12. Clicky Analytics

Clicky will provide basic analytics.

Define how analytics should be integrated while respecting the product's privacy-first philosophy.

The architecture should clearly separate:

* Product functionality
* Analytics instrumentation

Analytics must never become a hard dependency for core application functionality.

If Clicky is unavailable, the application should continue operating normally.

Avoid collecting unnecessary personal or behavioral data.

Detailed privacy implications will later be documented in `PRIVACY.md`.

---

# 13. Frontend Architecture

The frontend uses:

* Django templates
* Bootstrap 5.3.8

The frontend language is **Brazilian Portuguese**.

All:

* Source code
* Variable names
* Class names
* Function names
* Comments
* Technical documentation
* Prompts

must be written in **English**, unless there is a specific technical reason otherwise.

User-facing text should be written in **Brazilian Portuguese**.

Define conventions for:

* Templates
* Template inheritance
* Components/partials
* Forms
* Validation messages
* Flash messages
* Accessibility
* Responsive design
* Bootstrap usage
* JavaScript usage

Prefer server-rendered Django functionality and progressive enhancement where practical.

Do not introduce a JavaScript framework unless explicitly justified later.

---

# 14. Database Architecture

PostgreSQL 18.4 is the production database.

Define conventions for:

* Django ORM
* Models
* Relationships
* Constraints
* Indexes
* Migrations
* Transactions
* Query optimization
* N+1 prevention
* Database-level integrity
* Soft deletion, only if justified
* Data deletion
* Timestamps
* UUIDs vs integer IDs, if relevant

Do not duplicate business integrity rules only in Python when PostgreSQL/Django constraints can enforce them safely.

Avoid premature optimization.

---

# 15. Testing Strategy

Define a pragmatic testing strategy appropriate for a Micro-SaaS.

Cover:

* Unit tests
* Integration tests
* Django model tests
* Service/use-case tests
* View tests
* Form tests
* Authentication/authorization tests
* Payment/webhook tests
* Critical user journeys

Prioritize tests around:

* Business rules
* Security
* Permissions
* Payments
* Privacy
* Critical workflows

Do not require exhaustive testing of trivial framework behavior.

The `AGENTS.md` should define when tests are expected for a code change.

---

# 16. Code Quality

Define practical coding conventions for Python/Django.

Cover:

* Naming
* Type hints
* Docstrings
* Formatting
* Imports
* Error handling
* Exceptions
* Logging
* Comments
* Function/class size
* Complexity
* Dependency management

Prefer readable code over clever code.

Do not add comments that merely restate what the code already says.

Comments should explain **why**, not simply **what**.

---

# 17. Git & Conventional Commits

The repository is hosted on GitHub.

Use **Conventional Commits**.

Define:

* Commit format
* Allowed commit types
* Scope conventions
* Examples
* Rules for meaningful commits
* Rules against vague commits

Examples should be appropriate for this project.

Also define practical rules for:

* Branch naming
* Pull requests
* Code review
* Merge strategy
* Keeping commits focused

Do not create a complex Git workflow unsuitable for a small Micro-SaaS.

---

# 18. AI Coding Agent Rules

`AGENTS.md` will be consumed by AI coding agents.

This is especially important.

Define explicit behavioral rules for AI agents working in the repository.

Agents should:

* Read the relevant documentation before modifying code
* Treat `PRD.md` as the product source of truth
* Preserve existing architecture unless there is a justified reason to change it
* Avoid unnecessary dependencies
* Avoid unnecessary abstractions
* Never expose secrets
* Never hardcode credentials
* Write tests for meaningful behavior changes
* Run appropriate validation before finishing
* Explain architectural trade-offs when making significant changes
* Keep changes focused
* Avoid unrelated refactoring
* Respect existing naming conventions
* Update documentation when behavior changes
* Never silently change product requirements

Agents should also know what to do when requirements are ambiguous or contradictory.

Define a sensible escalation rule, such as:

1. Check `PRD.md`
2. Check relevant documentation
3. Inspect existing implementation
4. Prefer the smallest consistent solution
5. Flag unresolved ambiguity rather than inventing major behavior

---

# 19. Documentation Hierarchy

The project will eventually contain:

* `PRD.md`
* `AGENTS.md`
* `DESIGN.md`
* `TERMS.md`
* `PRIVACY.md`
* Potentially additional technical documentation

The documents must remain aligned.

Define the responsibility of each document and establish which document has authority over which type of decision.

For example:

* Product behavior → `PRD.md`
* Engineering architecture and coding rules → `AGENTS.md`
* UI/UX and visual system → `DESIGN.md`
* Legal terms → `TERMS.md`
* Privacy policy and data practices → `PRIVACY.md`

Avoid duplicating requirements across documents when possible.

When a requirement belongs primarily to another document, reference it instead of redefining it.

---

# 20. Deployment & Fly.io

Production will run on **Fly.io**.

Define deployment-level engineering rules appropriate for the platform.

Cover, where relevant:

* Production configuration
* Environment variables/secrets
* Database connectivity
* Static files
* Migrations
* Health checks
* Logging
* HTTPS
* Process management
* Deployment safety
* Rollbacks
* Database migration safety

Do not turn `AGENTS.md` into a full Fly.io deployment manual.

Focus on rules that developers and AI agents need to respect when changing the application.

---

# 21. Windows Development Environment

Development occurs on **Windows without WSL**.

Commands, scripts, tooling, and development instructions must account for this constraint.

Avoid assuming:

* Bash
* Linux-specific paths
* Linux-only commands
* WSL
* Unix-only tooling

When cross-platform commands are required, prefer solutions that work naturally on Windows or explicitly provide the appropriate Windows command.

Production-specific Linux/Fly.io behavior should remain isolated from local development instructions.

---

# 22. Dependency Management

Define rules for adding Python and frontend dependencies.

An AI agent or developer should not add a dependency simply because it makes a small task easier.

Before adding a dependency, consider:

* Can the standard library solve it?
* Can Django solve it?
* Can Bootstrap solve it?
* Does the dependency have an appropriate license?
* Is it actively maintained?
* Does it introduce security or supply-chain risk?
* Is the dependency justified by the product?

Prefer a small dependency footprint.

---

# 23. Observability & Error Handling

Define a pragmatic approach to:

* Application logs
* Errors
* Exceptions
* User-facing error messages
* Production debugging
* Sensitive-data redaction

Never expose internal exceptions, stack traces, credentials, SQL details, or sensitive information to end users in production.

Logs must not accidentally become a source of personal-data or secret leakage.

Keep observability appropriate for a Micro-SaaS rather than introducing a large observability platform prematurely.

---

# 24. Performance

Define sensible baseline performance rules.

Focus on:

* Efficient database queries
* Avoiding N+1 queries
* Appropriate indexes
* Efficient templates
* Static assets
* Pagination
* Reasonable payload sizes
* Caching only when justified

Do not introduce caching, queues, background workers, or complex performance infrastructure without evidence that they are necessary.

Follow **KISS and YAGNI**.

---

# 25. Required Output

Produce the complete **`AGENTS.md`**** Version 1.2** as a professional Markdown document.

The final document must be:

* Clear
* Objective
* Practical
* Concise enough to be usable by AI agents
* Detailed enough to prevent architectural drift
* Specific to Simpel
* Specific to the stated technology stack
* Appropriate for a Micro-SaaS
* Security-conscious
* Windows-development-friendly
* Fly.io-production-aware
* Consistent with the attached `PRD.md`

Use concrete rules rather than generic software-engineering advice.

Where useful, use:

* MUST
* MUST NOT
* SHOULD
* SHOULD NOT
* MAY

to make the strength of each rule explicit.

---

# 26. Critical Review Before Finalizing

Before producing the final `AGENTS.md`, perform a technical review of the proposed architecture.

Specifically check for:

1. Conflicts with the attached `PRD.md`
2. Django-specific anti-patterns
3. Over-engineering
4. Security vulnerabilities
5. Privacy risks
6. Environment/secrets leakage risks
7. Mercado Pago integration risks
8. Authentication/authorization risks
9. Fly.io deployment risks
10. Windows development incompatibilities
11. Excessive dependencies
12. Unnecessary architectural abstractions
13. Missing testing requirements
14. AI-agent-specific failure modes
15. Rules that belong in future documentation instead

If you find issues, resolve them in the final document where appropriate.

If something requires a product decision that cannot safely be inferred, document it as an **Open Question / Assumption** rather than silently inventing a requirement.

---

# 27. Final Principle

The most important architectural principle for Simpel is:

> **Build the simplest production-ready architecture that can safely support the product defined in ****`PRD.md`****, while keeping the codebase easy for both humans and AI coding agents to understand and evolve.**

Do not optimize for architectural sophistication.

Optimize for:

**Clarity + Security + Maintainability + Simplicity + Correctness.**

The final output should be the complete **`AGENTS.md`**** Version 1.2**, ready to be committed to the repository and used as the engineering source of truth for the project.
