# ResolveAI Database Module

This module manages the PostgreSQL database instance.

## Schema Migrations

SQLAlchemy database schemas are defined in `backend/models/`. Migrations will be handled by Alembic.

### Local Initialization

The container is orchestrated using the root `docker-compose.yml`. During the initial container startup, the database is seeded using `init.sql` via Postgres's automatic initialization entry point:
- Mount target: `/docker-entrypoint-initdb.d/init.sql`

## Structure

- `init.sql`: Sets up basic extensions (e.g., uuid-ossp, pgcrypto) and creates base tables/permissions.
- `pgdata/` (Docker Volume): Local file directory persisting database binary state.
