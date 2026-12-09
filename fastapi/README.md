# FastAPI Development

This directory contains standalone backend implementations developed using Python and FastAPI.

The focus is on understanding RESTful API development, HTTP communication, request handling, resource management, and the fundamental operations required to build backend applications.

---

## API Fundamentals

The fundamental API implementations focus on understanding how a FastAPI application is initialized, how endpoints are defined, and how the backend communicates with clients through HTTP requests and JSON responses.

These implementations establish the foundation for more complex backend development.

---

## HTTP Methods

Individual implementations demonstrate the responsibilities and behaviour of different HTTP request methods.

| Method | Responsibility |
|---|---|
| GET | Retrieves information from the backend. |
| POST | Submits data or creates a new resource. |
| PUT | Replaces an existing resource. |
| PATCH | Partially modifies an existing resource. |
| DELETE | Removes an existing resource. |

These implementations help establish an understanding of client-server communication and resource manipulation.

---

## CRUD Operations

CRUD represents the four fundamental operations used to manage application resources.

- **Create:** Adds new resources.
- **Read:** Retrieves existing resources.
- **Update:** Modifies existing resources.
- **Delete:** Removes resources.

CRUD implementations combine multiple HTTP methods within a single API, demonstrating how backend applications manage and expose resources.

---

## Resource Management

Resource-oriented implementations focus on designing APIs around specific entities, such as vehicles, drivers, or other structured datasets.

These implementations demonstrate how individual resources can be represented, accessed, and manipulated through API endpoints.

---

## Running an API

FastAPI applications can be executed using the Uvicorn ASGI server.

The general execution syntax is:

```bash
python -m uvicorn module_name:app --reload
```

Run the command from the directory containing the selected Python module.

- `module_name` represents the Python filename without the `.py` extension.
- `app` represents the FastAPI application instance.
- `--reload` enables automatic application reloading during development.

The exact module and application instance names depend on the selected implementation.

---

## API Documentation

FastAPI automatically generates interactive documentation for registered API endpoints.

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

These addresses assume the default Uvicorn host and port.

Swagger UI allows developers to inspect endpoints, submit HTTP requests, and examine API responses directly through a browser.

---

## Development Objective

The objective of this directory is to establish a practical foundation in API development before applying these concepts to modular backend applications, database integration, and larger backend systems.