# Library Management — Discovery Document

Concise discovery document for a Library Management application.

## Discovery phase
- Goal: define scope, key requirements, architecture and deployment approach so development can start.
- Deliverables: this discovery doc, API list, DB model draft, deployment recommendation.

## Definition — high-level scope
- A staff-facing system to manage library operations:
  - Maintain catalog of books (title, author, identifiers, metadata).
  - Maintain member records (contact, status).
  - Record borrowing and returning operations and query outstanding loans.
  - Basic reports for staff (overdue, inventory, active loans).

## Functional requirements
Core (must have):
1. CRUD for Books (create/update/delete/list/view).
2. CRUD for Members (create/update/delete/list/view).
3. Record Borrow: staff records when a member borrows a book (creates Loan record, sets due date).
4. Record Return: staff records returned books and close loans.
5. Query/List: list borrowed books (by member, by overdue, by date range).

Optional (nice-to-have):
- Overdue tracking and reminders.
- Fine tracking (manual or automated).
- Bulk import/export (CSV) of books/members.

## Non-functional requirements

Availability
- Target: 99.5% for staff-facing operations. Single-region deployment with DB backups and failover plan.

Scalability
- Expect modest scale (hundreds to low thousands of members). Design stateless API so web tier can scale horizontally.

Security
- HTTPS required. Role-based access: staff and admin roles. Passwords hashed; JWT session tokens for API.

Monitoring
- Health checks, basic request/error metrics, and job queue metrics.

Logging
- Structured logs (JSON) with request id, user id, endpoint and status. Retain logs for 30 days.

Performance
- Typical response targets: reads p95 < 300ms. Writes may be async for non-critical tasks (notifications).

Maintenance
- DB migrations (Alembic). Backups daily with point-in-time recovery. CI for automated deploys.

## Availability (details)
- Managed Postgres (multi-AZ) or nightly backups + PITR. Health probes on API; restart or replace failed service instances automatically.

## Scalability (details)
- Horizontal scaling for Flask containers behind a load balancer. Use read replicas if read load grows.

## Security (details)
- Enforce TLS, input validation, least privilege for DB credentials, IAM for cloud resources. Audit logs for sensitive actions.

## Monitoring & Logging (details)
- Collect metrics: request count, latency, error rates, DB connections, queue length.
- Centralized logs (CloudWatch/ELK) and dashboards (Grafana).

## Performance (details)
- Index columns used in search and filters (title, author, member_id). Cache cold-start expensive lists if needed.

## Maintenance (details)
- Use migrations, CI tests, and a staging environment. Document runbooks for restore and scaling.

## Identify components
- Client: Web UI used by staff (Angular or server-rendered UI).
- API: Flask REST services.
- Database: PostgreSQL (primary + optional read replicas).
- Cache/Queue: Redis (optional for caching and background jobs).
- Workers: Celery workers for scheduled tasks (overdue checks, emails).
- Storage: S3 for document/book cover storage.
- CI/CD: GitHub Actions or similar.

## High-level tech design
- REST API (Flask) that performs validation, authorization, and CRUD operations.
- SQLAlchemy ORM + Alembic for schema migrations.
- Background worker (Celery) for reminders and batch tasks.
- Dockerized services for consistent deployment.

## Components list
- Web UI (staff)
- Flask API
- PostgreSQL
- Redis (cache + broker)
- Celery workers
- S3 (covers & exports)
- Email provider (SendGrid/SES)
- Monitoring/Logging stack

## Components interactions
- Staff -> Web UI -> Flask API -> PostgreSQL for reads/writes.
- API -> Redis for cache & Celery broker -> Workers -> Email/S3/DB.

## Third-party service interactions
- Email (SendGrid/SES) for overdue/reminder emails.
- S3 for cover image and bulk export storage.

## Tech stack
- Python 3.10+, Flask, SQLAlchemy, Alembic, PostgreSQL, Redis, Celery, Docker.

## Assumptions
- Staff users operate from trusted networks; user volume is moderate.
- No public self-service borrowing flows — staff performs borrow/return.

## Risks
- Human data entry errors — provide validation and bulk-correction tools.
- Concurrent borrows for same copy — enforce DB-level constraints and transactions.
- Lost/late returns — policy needed; system can track but not enforce physical collection.

## Dependencies
- Managed Postgres (or Postgres instance), Redis (optional), Object storage, Email provider, CI provider.

## Limitations
- Initial design not for heavy public traffic or multi-branch enterprise scenarios. Add scaling & multi-tenancy later.

## Identify APIs (minimal and staff-focused)
Auth
- POST /auth/login {username,password} -> {token}
- POST /auth/logout

Books
- POST /books {metadata} — create book
- PUT /books/{id} — update
- GET /books[?q,&page] — list/search
- GET /books/{id} — details
- DELETE /books/{id}

Members
- POST /members {data}
- PUT /members/{id}
- GET /members[?q,&page]
- GET /members/{id}
- DELETE /members/{id}

Borrow/Loans
- POST /loans {book_id, member_id, due_date} — record borrow
- POST /loans/{id}/return {returned_at} — record return
- GET /loans?member_id= &status= &overdue= — query loans

Reports / Admin
- GET /reports/overdue
- GET /reports/inventory

Response envelope: {data, meta, errors}

## High-level components breakdown
- UI: list/search forms, borrow/return forms, member view, reports.
- API: controllers, services, repositories (DB layer).
- Workers: scheduled overdue checks, reminder emails.


## Database models (high-level)
- BookCopy {id, book_id, barcode, status(enum: available, on_loan, lost), location, added_at}
- Book {id, title, author, isbn, publisher, year, categories, description}
- Member {id, name, email, phone, address, membership_status, created_at}
- Loan {id, book_copy_id, member_id, borrowed_at, due_at, returned_at, status(enum)}
- Fine (optional) {id, member_id, loan_id, amount, paid}

Indexes: Book(title), Book(isbn), BookCopy(status), Member(email unique), Loan(member_id, status).

## Deployment architecture
- Recommended: AWS. Minimal production setup:
  - API: Docker images on EKS
  - ALB for HTTPS
  - Postgres: RDS (multi-AZ)
  - Redis: Elasticache (optional)
  - Storage: S3
  - CI: GitHub Actions -> build -> ECR -> deploy


## Complex components
- Concurrency in Loan creation (ensure a copy is available): requires DB transactions / row locking.
- Overdue/Cron jobs: scheduling and retries via Celery/beat.
