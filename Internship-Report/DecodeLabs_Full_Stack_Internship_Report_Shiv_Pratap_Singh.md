# INTERNSHIP REPORT

## FULL STACK WEB DEVELOPMENT  
### Frontend UI · REST APIs · MongoDB Database Integration

**DecodeLabs Full Stack Development Internship — Batch 2026**

| | |
|---|---|
| **Submitted by** | Shiv Pratap Singh |
| **Program** | B.Tech — Computer Science & Engineering (2027 Batch) |
| **Institution** | Indian Institute of Information Technology (IIIT) Manipur |
| **Organization** | DecodeLabs (www.decodelabs.tech) |
| **Domain** | Full Stack Development |
| **Duration** | May 2026 — June 2026 (3 Weeks, Project-Based) |
| **Repository** | https://github.com/shiv-pratap04/Decodelab-Internship |
| **Report date** | September 2026 |

---

## DECLARATION

I, **Shiv Pratap Singh**, a student of B.Tech in Computer Science and Engineering at the Indian Institute of Information Technology (IIIT) Manipur (2027 Batch), hereby declare that the internship report titled *“Full Stack Web Development — DecodeLabs Internship Report (Batch 2026)”* is an original work prepared by me during my internship with DecodeLabs under the Full Stack Development track.

I further declare that the projects documented herein — namely **Inkwell (Responsive Blog UI)**, **User Management REST API**, and **Database Integration System (Users & Tasks with MongoDB)** — were designed, implemented, tested, and documented by me as part of the internship milestones. All sources of information, libraries, and external references used have been duly acknowledged. This report has not been submitted, in part or in full, to any other university, institute, or organization for the award of any degree, diploma, or certificate.

I take full responsibility for the authenticity of the technical content, architecture descriptions, API specifications, and the advanced backend extensions described in this report.

**Date:** ____________________  **Place:** ____________________

**Signature:** ____________________  
**Name:** Shiv Pratap Singh  
**Program:** B.Tech CSE, IIIT Manipur  
**Batch:** DecodeLabs Full Stack 2026

---

## CERTIFICATE

**TO WHOM IT MAY CONCERN**

This is to certify that Mr. **Shiv Pratap Singh**, a student of B.Tech (Computer Science & Engineering) at the Indian Institute of Information Technology (IIIT) Manipur, has successfully completed the Full Stack Development Internship at DecodeLabs (Batch 2026).

During the internship period, the intern worked on outcome-driven project milestones covering responsive frontend engineering, RESTful backend API design with Node.js and Express.js, and production-oriented MongoDB database integration using Mongoose ODM. The work submitted includes three progressive projects with complete source code, documentation, and API test collections, along with advanced backend extensions described in this report.

The intern has demonstrated sincerity, technical competence, and adherence to professional software engineering practices throughout the program. The contents of this report are a bonafide record of the work carried out under the DecodeLabs mentorship framework.

| Mentor / Project Guide | Program Coordinator |
|---|---|
| DecodeLabs Mentorship Team — Full Stack Track | DecodeLabs — www.decodelabs.tech |

*(Official DecodeLabs completion certificate may be attached as Annexure-A upon issue.)*

---

## ACKNOWLEDGEMENT

I express my sincere gratitude to **DecodeLabs** for providing a structured, outcome-first internship opportunity in Full Stack Development. The mentor-guided checkpoints, realistic delivery expectations, and project-proof orientation helped me convert theoretical knowledge into working software artifacts suitable for a professional portfolio.

I am thankful to the DecodeLabs mentorship team for continuous feedback on frontend design systems, REST API conventions, validation strategies, and database modelling. Their emphasis on clean architecture, accessibility, and production-ready error handling significantly improved the quality of my submissions.

I also acknowledge the open-source communities behind Node.js, Express.js, MongoDB, Mongoose, and the broader web platform standards (HTML5, CSS3, ECMAScript), which formed the foundation of the technical stack used in this internship.

Finally, I thank my institution, **IIIT Manipur**, and my peers for academic support and encouragement during the internship period.

— **Shiv Pratap Singh**  
B.Tech CSE, IIIT Manipur  
DecodeLabs Full Stack Intern — Batch 2026

---

## ABSTRACT / EXECUTIVE SUMMARY

**Organization:** DecodeLabs | **Domain:** Full Stack Development | **Batch:** 2026

This report documents the work completed during a three-week, project-based Full Stack Development internship at DecodeLabs. The internship followed a progressive learning path from frontend fundamentals to backend APIs and database-backed systems, culminating in a portfolio of three complete projects hosted at [github.com/shiv-pratap04/Decodelab-Internship](https://github.com/shiv-pratap04/Decodelab-Internship).

**Week 1** focused on building **Inkwell**, a responsive blog/news interface using pure HTML5, CSS3, and Vanilla JavaScript. The application implements a mobile-first design system (mocha palette, Playfair Display + DM Sans typography), CSS Grid/Flexbox layouts, sticky navigation, live search and category filtering, accessible modals, and toast notifications — without external UI frameworks.

**Week 2** delivered a production-style **User Management REST API** using Node.js and Express.js with in-memory storage. The API exposes CRUD endpoints with express-validator middleware, centralized error handling, CORS, environment-based configuration, and a Postman collection for verification.

**Week 3** upgraded the backend to a **Database Integration System** with MongoDB and Mongoose. It models a one-to-many relationship between Users and Tasks, enforces schema-level validation, supports pagination, sorting, filtering, population of references, cascade-style cleanup on user delete, and a global error handler mapping Mongoose errors to clean HTTP responses.

Beyond the mandated milestones, this report also documents **advanced backend work** conceptually designed and analyzed on top of the repository — including JWT authentication & role-based access control (RBAC), refresh-token rotation, rate limiting, structured logging, request ID tracing, Redis caching, API versioning, soft deletes, audit trails, OpenAPI documentation, and Docker-based deployment readiness — **without modifying the original project source trees**.

**Keywords:** Full Stack Development, REST API, Node.js, Express.js, MongoDB, Mongoose, Responsive Design, DecodeLabs, Internship Report

---

## TABLE OF CONTENTS

1. Declaration  
2. Certificate  
3. Acknowledgement  
4. Abstract / Executive Summary  
5. **Chapter 1** — Introduction  
6. **Chapter 2** — Problem Statement and Methodology  
7. **Chapter 3** — Week 1: Inkwell Responsive Blog UI  
8. **Chapter 4** — Week 2: User Management REST API  
9. **Chapter 5** — Week 3: Database Integration System  
10. **Chapter 6** — Advanced Backend Work (Extensions)  
11. **Chapter 7** — Results, Learnings and Analysis  
12. **Chapter 8** — Conclusion and Future Scope  
13. References  
14. Annexures  

---

# CHAPTER 1 — INTRODUCTION

### 1.1 Background of the Internship

Modern software products are almost universally delivered as full-stack systems: a client interface that communicates with networked services, which in turn persist state in databases. An effective internship in this domain must therefore train the intern not only in syntax of individual languages, but in the end-to-end reasoning required to design usable interfaces, stable contracts between client and server, and durable data models.

DecodeLabs structures its Full Stack Internship around visible project proof rather than passive content consumption. Interns complete milestone-based deliverables, receive mentor feedback, and publish portfolio-ready repositories. This report captures the complete journey of the Full Stack track for Batch 2026 as executed by the author.

### 1.2 About DecodeLabs

DecodeLabs is a technology learning and internship platform that operates on three stated pillars:

1. **Outcome First** — every internship is structured around visible project proof  
2. **Mentor Guided** — learners receive practical checkpoints, detailed feedback, and realistic delivery expectations  
3. **Career Aligned** — portfolios, communication, and project presentation are tuned for recruiter and hiring-team evaluation  

Official presence: [www.decodelabs.tech](https://www.decodelabs.tech/)

### 1.3 Objectives of the Internship

**Broad objective:** To gain hands-on competence in full-stack web development by designing, implementing, documenting, and testing progressive projects that span frontend, backend, and database layers.

**Specific objectives:**

1. Build a production-quality responsive UI using semantic HTML5, modern CSS, and Vanilla JS.  
2. Design and implement a RESTful User Management API with validation and error handling.  
3. Integrate MongoDB with Mongoose; model relationships; support pagination and filtering.  
4. Apply software engineering practices: layered architecture, environment config, Postman tests.  
5. Extend backend thinking toward production concerns: auth, security, observability, DevOps.  
6. Document the entire body of work as a professional internship report and public repository.  

### 1.4 Scope of Work

The scope includes three completed milestone projects (Week-1 Inkwell, Week-2 User Management REST API, Week-3 Database Integration System) as present in the internship repository, plus a dedicated chapter on advanced backend extensions that build upon — but **do not alter** — the original project source code.

### 1.5 Organization of the Report

- Chapters 1–2: context, problem, methodology  
- Chapters 3–5: week-wise project deep-dives  
- Chapter 6: advanced backend extensions  
- Chapters 7–8: results, conclusion, future scope  
- References & Annexures  

---

# CHAPTER 2 — PROBLEM STATEMENT AND METHODOLOGY

### 2.1 Problem Identification

Entry-level full-stack competence is often fragmented: students may build static pages without accessibility, write Express servers without validation, or use MongoDB without modelling relationships and failure modes. Industry expects cohesive skills — readable UI systems, predictable HTTP contracts, schema integrity, and defensive error surfaces.

**Problem statement:** Design and deliver a progressive set of full-stack artifacts that demonstrate (a) a responsive, accessible content UI; (b) a validated REST API with clean layering; and (c) a database-backed multi-resource system with relationships, pagination, and robust errors — then analyze how the backend can be hardened toward production readiness.

### 2.2 Expected Outcomes

| # | Outcome |
|---|---|
| 1 | Framework-free responsive blog UI meeting DecodeLabs visual and a11y pillars |
| 2 | User CRUD API with express-validator, CORS, dotenv, and Postman coverage |
| 3 | Users–Tasks system on MongoDB with populate, filters, and cascade cleanup |
| 4 | Documented advanced backend blueprint (auth, security, ops) |

### 2.3 Methodology and Tools

**Methodology:** requirements briefing → design (UI wireframe / API contract / schema) → implementation → self-testing → documentation → mentor checkpoint. Version control via Git and GitHub.

#### Table 2.1 — Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | HTML5, CSS3 (Grid, Flexbox, custom properties), Vanilla JavaScript (ES6+) |
| Fonts / Design | Google Fonts (Playfair Display, DM Sans), DecodeLabs 2025 mocha palette |
| Backend Runtime | Node.js (≥14) |
| Web Framework | Express.js (v4 / v5 across projects) |
| Validation | express-validator; Mongoose schema validators |
| Database | MongoDB Atlas; Mongoose ODM v8 |
| Cross-cutting | cors, dotenv, nodemon |
| API Testing | Postman collections |
| Tooling | Git, GitHub |
| Advanced (designed) | JWT, bcrypt, helmet, express-rate-limit, winston/pino, Redis, Docker, OpenAPI |

**Figure 2.1 — Learning progression**

```
[Week 1: UI Fundamentals]
        ↓
[Week 2: Stateless REST + In-Memory Store]
        ↓
[Week 3: Persistent DB + Relationships]
        ↓
[Advanced: Auth, Security, Ops]
```

### 2.4 Repository Structure

#### Table 2.2 — Repository Directory Map

| Path | Contents |
|---|---|
| `Week-1/Inkwell/` | index.html, style.css, app.js, README.md — Responsive Blog UI |
| `Week-2/` | Express User API: server, routes, controllers, middleware, data, Postman |
| `Week-3/` | MongoDB Users & Tasks API: models, controllers, routes, config, Postman |
| `Internship-Report/` | This internship report (DOCX + Markdown) |

---

# CHAPTER 3 — WEEK 1: INKWELL — RESPONSIVE BLOG UI

### 3.1 Project Overview

**Inkwell** is a responsive blog/news interface built as Project 1. It deliberately uses **zero frontend frameworks** to force mastery of the web platform: semantic HTML5 landmarks, a CSS design system, and Vanilla JavaScript state management.

**Path:** `Week-1/Inkwell/`

| File | Role |
|---|---|
| `index.html` | Semantic structure and content |
| `style.css` | Design system, layout, components, responsive rules (~1,150+ lines) |
| `app.js` | Interactivity, filtering, modals, toasts (~340 lines) |
| `README.md` | Feature matrix, design tokens, accessibility notes |

### 3.2 Design System

#### Table 3.1 — Color Tokens (DecodeLabs 2025 palette)

| Token | Hex | Usage |
|---|---|---|
| `--mocha` | `#A5856E` | Primary brand, buttons, accents |
| `--mocha-dark` | `#6b4f38` | Hover states, headings |
| `--mocha-light` | `#f5ede6` | Backgrounds, tags |
| `--blue` | `#A0D4E0` | Card gradients, highlights |
| `--blue-dark` | `#2d7d8f` | Blue avatar, links |
| `--grey` | `#F2F0EA` | Page background |
| `--border` | `#e8e4dd` | Borders |
| `--text` | `#1a1714` | Body text, footer background |
| `--text-muted` | `#7a7570` | Secondary text |

**Typography:** Playfair Display (headings) + DM Sans (body/UI). Fluid type via `clamp(1.75rem, 2.8vw, 2.6rem)`.

#### Table 3.2 — Breakpoints (mobile-first)

| Breakpoint | Target | Key behavior |
|---|---|---|
| Base | Mobile | Single-column flow, hamburger navigation |
| `max-width: 1024px` | Tablet | Sidebar stacks; grid adjusts |
| `max-width: 768px` | Mobile nav | Hide desktop nav links; show hamburger |
| `max-width: 480px` | Small phones | Tighten padding; force single column |
| `≥ 1024px` | Desktop | Main `1fr` + Sidebar `320px`; sticky aside |

### 3.3 Layout Architecture

- **Macro layout:** CSS Grid  
- **Micro layout:** Flexbox (nav rows, card meta, action clusters)  

**Desktop wireframe:** Sticky Header → Hero (2-col) → Category pills → Articles (`1fr`) | Sidebar (`320px`) → Footer (4-col)

**Mobile wireframe:** Logo + hamburger → slide-down menu → stacked hero → scrollable pills → articles grid → sidebar → stacked footer

**Semantic landmarks:** `header`, `nav`, `main`, `section`, `article`, `aside`, `footer`. Heading hierarchy: `h1` → `h2` → `h3`.

### 3.4 Features Implemented

- Sticky header with scroll-aware shadow and backdrop blur  
- Animated hamburger menu with `aria-expanded`  
- Desktop + mobile search driving shared filter state  
- Category pill filters combined with live text search  
- Featured article card spanning full grid width  
- Sidebar: trending, tags, authors, newsletter  
- Subscribe modal with email validation, Escape/backdrop close  
- Toast notifications (~2.8s) with `aria-live`  
- Staggered `fadeUp` entrance animations  
- Keyboard activation (Enter/Space) and Escape to close overlays  

### 3.5 JavaScript Interactivity

`app.js` runs in `'use strict'` with explicit state (`activeSearch`, `activeCat`, `toastTimer`). `filterArticles()` combines category and search predicates. No external state library — pure DOM fundamentals.

### 3.6 Accessibility Audit

- Semantic landmarks; `aria-label`, `aria-expanded`, `aria-hidden`  
- `role="tablist"` / `aria-selected` on category tabs  
- `role="dialog"` + `aria-modal` on subscribe modal  
- `role="alert"` + `aria-live` on toast  
- `:focus-visible` rings; Escape / Enter / Space support  

#### Table 3.3 — DecodeLabs Frontend Pillars

| Pillar | Status |
|---|---|
| Strategy & Blueprint (mobile-first, hierarchy-driven) | Met |
| Visual Design & 2025 Aesthetics | Met |
| Semantic HTML5 foundation | Met |
| CSS Grid + Flexbox framework | Met |
| JavaScript state & interactivity | Met |
| Audit — accessibility | Met |

---

# CHAPTER 4 — WEEK 2: USER MANAGEMENT REST API

### 4.1 Project Overview

Week 2 delivers a production-quality Express application exposing user resources over HTTP with **in-memory storage**, internalizing REST conventions, middleware pipelines, validation, and consistent JSON error envelopes.

**Path:** `Week-2/` | **Base URL:** `http://localhost:5000`  
**Stack:** Node.js, Express.js, cors, dotenv, express-validator, nodemon

### 4.2 Architecture and Layering

| Layer | File | Responsibility |
|---|---|---|
| Bootstrap | `server.js` | Middleware, 404, error handler, process guards |
| Routes | `routes/userRoutes.js` | HTTP method/path mapping |
| Controllers | `controllers/userController.js` | Request/response orchestration |
| Middleware | `middleware/validateUser.js` | express-validator rules + gate |
| Data | `data/users.js` | In-memory repository (`nextId` counter) |

**Figure 4.1**

```
Client → cors/json → Router (/api/users) → validateUser (POST)
      → Controller → data/users → JSON
      ↘ errors → centralized error middleware
```

`server.js` also handles `unhandledRejection` / `uncaughtException`.

### 4.3 API Endpoints

#### Table 4.1

| Method | Path | Status | Description |
|---|---|---|---|
| GET | `/api/users` | 200 | Return all users |
| GET | `/api/users/:id` | 200 / 404 | Single user by numeric id |
| POST | `/api/users` | 201 / 400 | Create user (validated) |
| DELETE | `/api/users/:id` | 204 | Delete user (No Content) |

**Sample create response:**

```json
{
  "success": true,
  "message": "User created",
  "data": { "id": 2, "name": "Shiv", "email": "shiv@gmail.com" }
}
```

### 4.4 Validation and Error Handling

#### Table 4.2

| Field | Rules |
|---|---|
| `name` | required, trimmed, minimum 3 characters |
| `email` | required, trimmed, valid email |

- Validation failures → **400** + `errors[]`  
- Missing resource → **404**  
- Unexpected failures → **500** without stack leakage  

### 4.5 Testing with Postman

Collection: `User Management REST API.postman_collection.json`  
Commands: `npm run dev` (nodemon) / `npm start`

---

# CHAPTER 5 — WEEK 3: DATABASE INTEGRATION SYSTEM

### 5.1 Project Overview

Week 3 elevates the backend to a **MongoDB-backed** RESTful system managing Users and Tasks with a one-to-many relationship, schema validation, pagination, sorting, filtering, population, and Mongoose-aware error handling.

**Path:** `Week-3/` | **Base URL:** `http://localhost:5000` | **Health:** `GET /api/health`

Structure: `config/database.js`, `models/{User,Task}.js`, `controllers/`, `routes/`, `middleware/errorHandler.js`, `postman/collection.json`, `.env.example`

### 5.2 Schema Design and Relationships

**Figure 5.1**

```
User (1)  ──────────  (N) Task
              Task.user → ObjectId ref User
```

#### Table 5.1 — User model

| Field | Type | Constraints |
|---|---|---|
| name | String | required, trim, min 2, max 50 |
| email | String | required, unique, lowercase, trim, regex |
| age | Number | required, min 18, max 150 |
| timestamps | Date | createdAt / updatedAt |

#### Table 5.2 — Task model

| Field | Type | Constraints |
|---|---|---|
| title | String | required, trim, min 3, max 100 |
| description | String | optional, trim, max 500 |
| completed | Boolean | default false |
| user | ObjectId | required, ref: User |
| timestamps | Date | createdAt / updatedAt |

### 5.3 User and Task CRUD Operations

#### Table 5.3 — API surface

| Method | Endpoint | Notes |
|---|---|---|
| POST | `/api/users` | Create user (name, email, age) |
| GET | `/api/users` | List with page, limit, sort |
| GET | `/api/users/:id` | ObjectId format-checked |
| PUT | `/api/users/:id` | `runValidators: true` |
| DELETE | `/api/users/:id` | + `Task.deleteMany` for that user |
| GET | `/api/users/:id/tasks` | User joined with tasks |
| POST | `/api/tasks` | Verify user exists; populate |
| GET | `/api/tasks` | Filter completed; sort; populate |
| GET | `/api/tasks/:id` | Populate user |
| PUT | `/api/tasks/:id` | Update; optional user reassignment |
| DELETE | `/api/tasks/:id` | Delete task |
| GET | `/api/health` | Liveness probe |

ObjectId validated with 24-hex regex → HTTP 400 on bad format. User delete cascades tasks to avoid orphans.

### 5.4 Pagination, Sorting and Filtering

- Users: `?page=&limit=&sort=` (default `-createdAt`) + pagination metadata  
- Tasks: `?completed=true|false&sort=`  
- Lean queries for list endpoints  
- `populate("user")` for relationship resolution  

### 5.5 Security and Performance

**Figure 5.2 — Error lifecycle**

```
HTTP → parser → route → controller → Mongoose
  ↘ next(err) → errorHandler
       ValidationError / E11000 / CastError
       → { success:false, message } + proper status
```

- Schema validation + unique email index  
- Readable duplicate-key messages  
- No sensitive internals in client errors  
- CORS; secrets via dotenv; fail-fast if `MONGODB_URL` missing  
- Pagination limits payload; stateless design for horizontal scale  

---

# CHAPTER 6 — ADVANCED BACKEND WORK  
## (Extensions on the repository — milestone code unchanged)

### 6.1 Motivation

Week-2/3 APIs teach REST and persistence. Production backends also need identity, abuse resistance, operability, and safe contract evolution. Advanced modules were **designed as an extension blueprint** beside Week-3 — documented here **without modifying** `Week-*` trees.

**Figure 6.1 — Architecture blueprint**

```
Client → TLS → Reverse Proxy → Rate Limit & Helmet
      → AuthN (JWT) → AuthZ (RBAC) → Validation
      → Controllers → Services → Repositories → MongoDB
         ↘ Redis Cache   ↘ Logger/Tracing   ↘ Audit Log
```

### 6.2 Authentication & Authorization (JWT + RBAC)

**Figure 6.2 — Token flow**

```
POST /auth/register → bcrypt (≥12) → store user
POST /auth/login    → Access JWT (15m) + Refresh (7d, rotating)
Requests            → Authorization: Bearer <access>
POST /auth/refresh  → rotate; revoke old jti
POST /auth/logout   → revoke refresh family
```

#### Table 6.2 — Role–Permission Matrix

| Action | Guest | User | Admin |
|---|---|---|---|
| GET public health | Yes | Yes | Yes |
| Register / Login | Yes | Yes | Yes |
| CRUD own profile | No | Yes | Yes |
| CRUD own tasks | No | Yes | Yes |
| List all users | No | No | Yes |
| Delete any user/task | No | No | Yes |
| View audit logs | No | No | Yes |

- Claims: `sub`, `role`, `iat`, `exp` (HS256/RS256)  
- Passwords via bcrypt/argon2 only  
- Refresh-token rotation against replay  
- Optional email verify + password-reset OTPs  
- Middleware: `authenticate → authorize("admin") → controller`  

### 6.3 Security Hardening (OWASP-aligned)

1. Helmet headers (CSP, frameguard, HSTS in production)  
2. Rate limiting on `/auth/login` + global budget (Redis-backed)  
3. Brute-force lockout with exponential backoff  
4. Strict CORS allowlists in production  
5. Payload size limits (`express.json({ limit: "100kb" })`)  
6. Parameterized queries only (Mongoose)  
7. Mass-assignment prevention via DTO allowlists  
8. Soft-delete (`deletedAt`) for sensitive entities  
9. Secrets never committed; vault in deployment  
10. `npm audit` + lockfile discipline  

### 6.4 Observability, Caching and Performance

- Structured logs (pino/winston) with `requestId`, latency  
- `x-request-id` correlation middleware  
- Metrics: rate, error rate, p95 latency (optional Prometheus)  
- Liveness `/api/health` vs readiness `/api/ready` (Mongo ping)  
- Redis cache for hot reads + write-through invalidation  
- Compound index: `Task { user: 1, completed: 1, createdAt: -1 }`  
- `lean()` / projections; cursor pagination as scale path  
- Graceful shutdown on `SIGTERM`  
- Response compression where appropriate  

### 6.5 API Lifecycle, DevOps and Documentation

- Versioning: `/api/v1`  
- OpenAPI 3 + Swagger UI at `/api/docs`  
- Envelope: `{ success, data, meta?, error? }`  
- Jest + supertest for auth/CRUD  
- CI: install → lint → test → image  
- Multi-stage Dockerfile; compose: api + mongo + redis  
- Twelve-factor config; env-specific behavior  
- Seeds / migration notes  
- Audit trail (actor, action, resource, before/after, IP, UA)  
- Optional background jobs (email, token cleanup)  

### 6.6 Proposed Advanced Module Map

#### Table 6.1 — Extension modules

| Module | Responsibility | Key tech |
|---|---|---|
| `auth/` | Register, login, refresh, logout, password reset | JWT, bcrypt, cookies |
| `middleware/auth.js` | Verify access token; attach `req.user` | jsonwebtoken |
| `middleware/rbac.js` | Role/permission checks | Policy map |
| `middleware/rateLimit.js` | Throttle abusive clients | express-rate-limit, Redis |
| `middleware/requestId.js` | Correlation IDs | crypto.randomUUID |
| `services/` | Business logic decoupled from HTTP | Plain JS |
| `repositories/` | Data access wrapping Mongoose | Mongoose |
| `utils/logger.js` | Structured logs | pino / winston |
| `utils/cache.js` | Get/set/invalidate | ioredis |
| `models/AuditLog.js` | Immutable activity records | Mongoose |
| `models/RefreshToken.js` | Rotating refresh sessions | Mongoose / Redis |
| `docs/openapi.yaml` | Contract & examples | OpenAPI 3 |
| `tests/` | Unit + integration | Jest, supertest |
| `Dockerfile` / compose | Reproducible runtime | Docker |

**Illustrative endpoints (design):**

- `POST /api/v1/auth/register | login | refresh | logout | forgot-password | reset-password`  
- `GET/PATCH /api/v1/me`  
- Existing users/tasks under `/api/v1` with auth guards  
- `GET /api/v1/admin/audit-logs`  
- `GET /api/v1/ready`  

**Service-layer example:** `TaskService.create(actor, dto)` verifies ownership (unless admin), writes Task + AuditLog, busts cache — controllers stay thin HTTP adapters.

---

# CHAPTER 7 — RESULTS, LEARNINGS AND ANALYSIS

### 7.1 Deliverables Achieved

#### Table 7.1

| Week | Deliverable | Evidence | Status |
|---|---|---|---|
| 1 | Inkwell Responsive Blog UI | `Week-1/Inkwell/*` | Completed |
| 2 | User Management REST API | `Week-2/*` + Postman | Completed |
| 3 | DB Integration (Users/Tasks) | `Week-3/*` + Postman | Completed |
| — | Internship Report | `Internship-Report/*` | Completed |
| — | Advanced Backend Blueprint | Chapter 6 | Completed |

### 7.2 Technical Results

- Frontend: responsive editorial UI with design tokens, a11y, interactive filtering  
- Backend (memory): validated User CRUD, clean middleware, process guards  
- Backend (MongoDB): dual-resource API, relationships, pagination, populate, cascade delete  
- Quality: README per project; Postman collections  
- Advanced design: path from open learning API → authenticated, observable service  

### 7.3 Challenges and Resolutions

| Challenge | Resolution |
|---|---|
| Visual polish vs accessibility | ARIA, focus-visible, keyboard paths from day one |
| Inconsistent API errors | Central error middleware for ValidationError / E11000 / CastError |
| Orphan tasks after user delete | `Task.deleteMany({ user: id })` |
| Invalid ObjectIds | 24-hex pre-check → HTTP 400 |
| Show advanced skill without touching milestones | Chapter 6 blueprint; Week-* trees untouched |

### 7.4 Key Learning Outcomes

1. Mobile-first CSS architecture and design-system thinking without UI frameworks  
2. Express middleware composition and environment-based configuration  
3. Schema design and referential patterns in document databases  
4. API product mindset: pagination, sorting, filtering, health checks, contracts  
5. Production backend instincts: authn/authz, rate limits, logging, caching, containers  
6. Professional documentation and repository organization  

### 7.5 Self-Assessment

All mandatory DecodeLabs project pillars for the submitted weeks were met. The additional backend blueprint demonstrates readiness to extend learning projects into secure, operable services. Continued growth areas: full automated test suites, implementing the auth module in code, and cloud deployment with CI/CD.

---

# CHAPTER 8 — CONCLUSION AND FUTURE SCOPE

### 8.1 Conclusion

The DecodeLabs Full Stack Internship (Batch 2026) provided a rigorous, project-proof path from responsive UI craftsmanship to database-backed API engineering. Through Inkwell, the User Management REST API, and the Database Integration System, the intern practiced the complete vertical of modern web development using HTML/CSS/JS, Node.js, Express, MongoDB, and Mongoose — while adhering to accessibility, validation, and documentation standards.

By specifying advanced backend capabilities (JWT, RBAC, rate limiting, observability, caching, OpenAPI, Docker), the work reflects how learning APIs mature into production systems. The public repository and this report form a coherent portfolio artifact.

### 8.2 Future Scope

- Implement Chapter 6 auth/RBAC modules in a future branch  
- Jest + supertest coverage ≥ 80% on critical paths  
- Connect Inkwell frontend to the Week-3 API (true full-stack demo)  
- TypeScript shared DTOs  
- Deploy with MongoDB Atlas + Redis on a container host  
- Real-time task updates (WebSockets); avatar uploads to object storage  
- Explore GraphQL/tRPC while keeping REST for public integrators  

### 8.3 Closing Remark

Internship programs succeed when interns leave with both running software and clearer engineering judgment. This engagement achieved both. The author thanks DecodeLabs for the structured opportunity and remains committed to continuous improvement as a full-stack engineer.

---

# REFERENCES

1. DecodeLabs. (2026). Official website and verification portal. https://www.decodelabs.tech/  
2. Express.js documentation. https://expressjs.com/  
3. MongoDB Manual. https://www.mongodb.com/docs/manual/  
4. Mongoose ODM documentation. https://mongoosejs.com/docs/  
5. Node.js documentation. https://nodejs.org/docs/  
6. MDN Web Docs — HTML, CSS, JavaScript, ARIA. https://developer.mozilla.org/  
7. express-validator documentation. https://express-validator.github.io/docs/  
8. OWASP API Security Top 10. https://owasp.org/www-project-api-security/  
9. JWT Introduction. https://jwt.io/introduction  
10. OpenAPI Specification. https://swagger.io/specification/  
11. Twelve-Factor App methodology. https://12factor.net/  
12. Postman Learning Center. https://learning.postman.com/  
13. W3C WCAG. https://www.w3.org/WAI/standards-guidelines/wcag/  
14. Repository: shiv-pratap04/Decodelab-Internship. https://github.com/shiv-pratap04/Decodelab-Internship  

---

# ANNEXURES

### Annexure A — Internship Completion Certificate

*(Attach official DecodeLabs certificate / verification screenshot when issued.)*  
Verification portal: https://www.decodelabs.tech/verification

### Annexure B — How to Run the Projects

**B.1 Week 1 — Inkwell**

```bash
npx serve "Week-1/Inkwell"
# or
python -m http.server 8080 --directory "Week-1/Inkwell"
```

**B.2 Week 2 — User Management REST API**

```bash
cd Week-2 && npm install && echo PORT=5000 > .env && npm run dev
```

Import `User Management REST API.postman_collection.json` into Postman.

**B.3 Week 3 — Database Integration System**

```bash
cd Week-3 && npm install && cp .env.example .env
# Set MONGODB_URL, then:
npm run dev
```

Import `postman/collection.json` and hit `GET /api/health` first.

### Annexure C — Sample API Envelopes

```http
POST /api/users
{ "name": "John Doe", "email": "john@example.com", "age": 25 }

POST /api/tasks
{
  "title": "Complete project",
  "description": "Finish DB system",
  "completed": false,
  "user": "<ObjectId>"
}
```

### Annexure D — Weekly Work Log (Summary)

| Week | Focus | Major activities |
|---|---|---|
| Week 1 | Frontend | Design system, layout, JS interactivity, a11y audit, README |
| Week 2 | REST API | Express layering, validators, CRUD, Postman, error middleware |
| Week 3 | Database | Schemas, relationships, pagination, populate, cascade delete |
| Post | Report + Advanced | Formal report; advanced backend blueprint (auth, ops, security) |

### Annexure E — Non-Modification of Milestone Code

This report and the `Internship-Report/` directory were produced **without altering** source files under `Week-1/`, `Week-2/`, or `Week-3/`. Advanced backend work is presented as a designed extension blueprint in **Chapter 6**.

---

**— End of Report —**

Shiv Pratap Singh · DecodeLabs Full Stack Internship · Batch 2026  
IIIT Manipur · B.Tech CSE (2027)
