# Interest Rate Tracker

## Project Overview

This project is a backend application built using Django, Django REST Framework, and PostgreSQL. It imports interest rate data from a Parquet file into a PostgreSQL database and exposes REST APIs to retrieve the stored rate information.

The application demonstrates handling large datasets (approximately 1 million records), efficient bulk data insertion, normalized database design, and REST API development.

---

## Features

* Import rate data from a Parquet file
* Store provider and rate information in PostgreSQL
* Normalized database schema using foreign key relationships
* REST API for retrieving rate information
* Bulk database insertion for improved performance
* Database indexing for faster queries
* Idempotent provider import using `ignore_conflicts=True`

---

## Technology Stack

* Python 3.10
* Django 5.x
* Django REST Framework
* PostgreSQL
* Pandas
* PyArrow

---

## Project Structure

```
rate-tracker/
│
├── config/
├── rates/
│   ├── management/
│   │   └── commands/
│   │       └── seed_data.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── migrations/
│
├── requirements.txt
├── README.md
└── DECISIONS.md
```

---

## Database Design

### Provider

Stores unique financial institutions.

| Field | Description   |
| ----- | ------------- |
| id    | Primary Key   |
| name  | Provider Name |

---

### Rate

Stores individual interest rate records.

| Field           | Description               |
| --------------- | ------------------------- |
| provider        | Foreign Key to Provider   |
| rate_type       | Type of rate              |
| rate_value      | Interest rate             |
| effective_date  | Effective date            |
| ingestion_ts    | Import timestamp          |
| source_url      | Source URL                |
| raw_response_id | Unique identifier         |
| currency        | Currency                  |
| created_at      | Record creation timestamp |

---

## Setup Instructions

### Clone Repository

```bash
git clone <repository-url>
cd rate-tracker
```

---

### Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Configure PostgreSQL

Create a PostgreSQL database and update the database configuration inside `config/settings.py`.

---

### Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### Import Data

Place the `rates_seed.parquet` file in the project root.

Run:

```bash
python manage.py seed_data
```

---

### Start Server

```bash
python manage.py runserver
```

---

## API

### Get Rates

```
GET /api/rates/
```

Returns the list of imported rate records.

---

## Performance Considerations

* Bulk insertion using `bulk_create()`
* Batch processing (5,000 records per batch)
* Database indexes on frequently queried fields
* Provider normalization to reduce duplicate storage

---

## AI Usage

AI tools were used as development assistants to:

* Explain Django REST Framework concepts
* Review database schema design
* Suggest performance improvements
* Assist in debugging import logic
* Generate documentation drafts

All generated code was reviewed, tested, and modified before being incorporated into the project.

---

## Future Improvements

* Pagination
* Filtering
* Search functionality
* Ordering support
* Authentication
* Swagger/OpenAPI documentation
* Docker support
* Unit and integration tests
* Background processing using Celery
