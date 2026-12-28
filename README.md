## Python for Data Engineering

A practical Python repository focused on developing real-world data engineering skills through hands-on examples, reusable code, and end-to-end ETL pipeline implementations.

The project covers Python fundamentals, data processing, API integration, database connectivity, and production-oriented data engineering practices.

## Project Objectives

* Develop clean, readable, and reusable Python code.
* Apply Python concepts to real-world data engineering scenarios.
* Build modular ETL pipelines using Python.
* Understand file processing, API integration, and database operations.
* Apply logging, exception handling, and unit testing.
* Demonstrate practical Python engineering skills through GitHub.

## Technology Stack

Technology	Purpose
Python	Core programming language
Pandas	Data manipulation and transformation
NumPy	Numerical operations
Requests	REST API integration
SQLAlchemy	Database connectivity
PostgreSQL	Relational database
PyArrow	Parquet and columnar data processing
Pytest	Unit testing
Git & GitHub	Version control

## Project Modules

Module	Description
01	Python Fundamentals
02	Advanced Python
03	File Handling and Data Processing
04	REST API Integration
05	Database Connectivity
06	End-to-End Retail ETL Pipeline
07	Production-Oriented Python Practices

## Project Architecture

The final project will implement a modular ETL architecture.

             DATA SOURCES
                  |
          +-------+-------+
          |       |       |
         CSV    JSON     API
          |       |       |
          +-------+-------+
                  |
                  v
           PYTHON EXTRACT
                  |
                  v
          DATA TRANSFORMATION
                  |
                  v
             DATA LOADING
                  |
                  v
             POSTGRESQL
                  |
                  v
          BUSINESS REPORTING

```text
python-data-engineering/
│
├── 01_python_fundamentals/
│   ├── 01_variables_and_data_types.py
│   ├── 02_conditions_and_loops.py
│   ├── 03_functions.py
│   ├── 04_customer_data.py
│   └── README.md
│
├── 02_advanced_python/
│
├── 03_data_processing/
│
├── 04_api_integration/
│
├── 05_database_connectivity/
│
├── 06_retail_data_pipeline/
│   ├── data/
│   │   ├── raw/
│   │   └── processed/
│   │
│   ├── src/
│   │   ├── extract.py
│   │   ├── transform.py
│   │   ├── load.py
│   │   └── pipeline.py
│   │
│   ├── tests/
│   └── README.md
│
├── requirements.txt
├── .gitignore
└── README.md
```
## Development Environment

* Python 3.10+
* Visual Studio Code
* Git
* Virtual Environment

## Getting Started

Clone the repository:

git clone YOUR_REPOSITORY_URL
cd python-data-engineering

Create a virtual environment:

python3 -m venv .venv

Activate the environment:

source .venv/bin/activate

Install dependencies when required:

pip install -r requirements.txt

## Engineering Principles

This project follows three core principles:

1. Simple, readable, and reusable Python code.
2. Real-world data engineering examples.
3. No unnecessary frameworks or overengineering.

Each module includes practical examples, explanations, and implementation exercises.

## Project Status

Currently under development.

Modules and implementations will be added incrementally as the project progresses.
