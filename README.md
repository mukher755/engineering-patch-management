
# Engineering Patch Management System

## Project Overview

This application was developed as a semester project for
CS 348: Information Systems at Purdue University.

The Engineering Patch Management System provides a centralized
platform for tracking patch deployments across engineering teams
and technology systems.

The project is inspired by enterprise patch management processes
and uses synthetic sample data.

## Technologies Used

- Python
- Flask
- MySQL
- HTML
- Jinja2
- MySQL Connector/Python
- Python-dotenv

## Database Design

The relational database consists of four tables:

- EngineeringTeams: Stores engineering team information.
- Systems: Stores technology systems associated with engineering teams.
- Patches: Stores patch information and severity levels.
- PatchDeployments: Tracks deployment statuses and dates.

The tables are connected through primary and foreign key
relationships.

## Application Features

### Deployment Management

- View existing patch deployments.
- Add new patch deployments.
- Edit patch and deployment information.
- Delete deployment records.
- Dynamically retrieve system options from the database.

### Reporting and Analytics

Users can filter deployment records by:

- Engineering team
- System
- Patch severity
- Deployment status
- Start date
- End date

The application also calculates:

- Total deployments
- Successful deployments
- Failed deployments
- Pending deployments
- Deferred deployments
- Deployment success rate

## Database Security and Optimization

### SQL Injection Protection

All user-provided SQL values are passed through parameterized
queries. Dynamic report filters are constructed using predefined
SQL conditions, while user-provided values are passed separately.

Database credentials are stored in environment variables rather
than being hardcoded into the application.

### Indexing

The database uses primary key and foreign key indexes to support
record retrieval, joins, and relational integrity.

Two additional B-tree indexes were implemented:

- idx_deployment_date: Supports deployment date range filtering.
- idx_status_date: Composite index supporting deployment status
  and date range filtering.

MySQL EXPLAIN was used to verify that the report queries select
these indexes.

### Transactions and Isolation Levels

INSERT, UPDATE, and DELETE operations use explicit transactions
with commit and rollback handling.

The application uses the REPEATABLE READ isolation level.

The reporting functionality uses a read-only transaction to
ensure that deployment records and aggregate statistics are
retrieved from the same consistent database snapshot.

All database tables use the InnoDB storage engine.

## Installation and Setup

### Prerequisites

- Python 3
- MySQL 8.0.16 or later
- pip

### 1. Install Dependencies

Run:

```bash
python -m pip install -r requirements.txt
```

### 2. Initialize the Database

For a fresh database, execute schema.sql in MySQL Workbench.

Then execute seed_data.sql to populate the database with
synthetic sample records.

### 3. Configure Environment Variables

Create a .env file in the project directory using
.env.example as a template.

Provide your own MySQL credentials.

The .env file should not be committed to GitHub.

### 4. Run the Application

```bash
python app.py
```

Open the following URL in your browser:

http://127.0.0.1:5000/

## AI Usage

ChatGPT was used as a development and learning assistant
throughout this project.

AI assistance included:

- Database schema design and refinement
- Flask application development
- SQL query development
- Debugging and troubleshooting
- Index selection and EXPLAIN interpretation
- Transaction and isolation level implementation
- Project documentation

The application was tested incrementally to verify its
functionality and database behavior.

## Academic Context

This project was developed for CS 348 at Purdue University
during the Fall 2026 semester.
