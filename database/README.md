# Database Management & Persistence

This directory contains the database components responsible for defining, storing, and providing access to data used by backend applications.

The database layer provides persistent storage and enables Python applications to interact with relational data through SQL operations.

---

## Database Components

### connection.py

The `connection.py` file is responsible for establishing connectivity between the Python application and the database.

Its purpose is to provide the backend with programmatic access to stored data, allowing application components to perform database operations.

These operations may include:

- Retrieving existing records.
- Inserting new records.
- Updating stored information.
- Deleting records.

Separating database connectivity from API routing helps reduce duplicated connection logic and improves application maintainability.

### schema.sql

The `schema.sql` file defines the structural organization of the database.

A database schema describes how information is organized and stored, including:

- Tables
- Columns
- Data types
- Primary keys
- Relationships and constraints

The schema provides the structural foundation upon which database operations are performed.

### seed.sql

The `seed.sql` file contains SQL statements used to populate the database with initial or sample records.

Seed data provides an initial dataset that can be used during application development, API testing, and database experimentation.

Separating seed data from the database schema allows the database structure and its initial records to be managed independently.

### backend.db

The `backend.db` file is the SQLite database used for persistent data storage.

Unlike the schema and seed scripts, this file contains the actual database structure and stored records.

It provides local persistence without requiring a separate database server.

---

## Database Working Mechanism

The database components serve different but complementary responsibilities.

- The schema defines how information is structured.
- The seed script provides initial records.
- The database file stores the information.
- The connection module enables Python applications to access the stored information.

When an API requires persistent data, the database connection provides a mechanism through which the application can perform SQL operations and retrieve or modify records.

---

## Database Design Principles

- Separation of database structure and data.
- Reusable database connectivity.
- Persistent data storage.
- Consistent data organization.
- Separation of database operations from API routing.

---

## Development Objective

The objective of this directory is to establish a reusable database foundation for backend applications while developing an understanding of relational databases, SQL operations, database connectivity, and persistent data management.