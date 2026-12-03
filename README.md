# Student Management App

A REST API for managing students, built with **FastAPI** and structured in layers (controller → service → repository) so the storage can be swapped without changing the business logic. Infrastructure is defined with **AWS CDK**.

## Tech stack

- Python 3.13
- FastAPI + Uvicorn
- Pydantic (data validation)
- AWS CDK (infrastructure as code)
- Amazon DynamoDB (via boto3)
- Poetry (dependency management)

## Project structure

```
.
├── main.py                 # Controller: API routes
├── models.py               # Pydantic models (Student, CreateStudentInput)
├── service/
│   └── student_service.py  # Business logic (e.g. generating student ids)
├── repositories/
│   ├── student_interface.py            # Abstract repository (the contract)
│   ├── inmemory_student_repository.py  # In-memory storage
│   └── dynamodb_student_repository.py  # DynamoDB storage (in progress)
└── infra/
    ├── app.py              # CDK app entry point
    ├── cdk.json
    └── stacks/
        └── student_api_stack.py  # DynamoDB table (PK/SK)
```

## Architecture

```
Request → Controller (main.py) → Service → Repository → Storage
```

- **Controller** receives HTTP requests and passes validated data to the service.
- **Service** holds the business rules and never deals with HTTP or storage details.
- **Repository** handles saving and loading data. The service depends only on the abstract `StudentRepository`, so the in-memory and DynamoDB implementations are interchangeable. The implementation is chosen in `main.py`.

## Getting started

Install dependencies:

```bash
poetry install
```

Run the API:

```bash
poetry run uvicorn main:app --reload
```

The API runs at http://127.0.0.1:8000, with interactive docs at http://127.0.0.1:8000/docs.

## API endpoints

| Method | Path        | Description          |
|--------|-------------|----------------------|
| GET    | `/health`   | Health check         |
| GET    | `/students` | List all students    |
| POST   | `/students` | Create a new student |

### Example

Create a student:

```bash
curl -X POST localhost:8000/students \
  -H "Content-Type: application/json" \
  -d '{"first_name": "John", "last_name": "Doe", "date_of_birth": "2000-01-01"}'
```

List students:

```bash
curl localhost:8000/students
```

## Infrastructure

The CDK app in `infra/` defines a DynamoDB table with a `PK` partition key and `SK` sort key, using on-demand billing.

```bash
cd infra
cdk synth     # generate the CloudFormation template
cdk deploy    # deploy to AWS (requires `cdk bootstrap` once per account/region)
cdk destroy   # remove the stack
```

## Status

- [x] Create and list students (in-memory storage)
- [x] DynamoDB table defined in CDK
- [ ] Get a single student by id
- [ ] DynamoDB repository
- [ ] Deploy the API to AWS
