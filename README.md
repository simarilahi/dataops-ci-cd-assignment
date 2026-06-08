# DataOps CI/CD Assignment

This project is a simple teaching example for learning **DataOps concepts**. It is not designed to be a real production data platform. The goal is to help students understand how common DevOps practices can be applied to data engineering work.

By completing this project, students practise:

- building a small Python ETL pipeline
- cleaning raw data and saving processed data
- writing automated tests for data quality
- running tests automatically with GitHub Actions
- using Docker to make the pipeline reproducible
- using Terraform as a basic Infrastructure as Code example

## Why This Project Exists

In real data engineering teams, pipelines should be easy to run, easy to test, and safe to change. DataOps brings software engineering practices into data work so teams can catch problems early and deliver data more reliably.

This assignment keeps the example intentionally small so students can focus on the concepts:

- **ETL**: extract, transform, and load data
- **Testing**: check that processed data meets expectations
- **CI/CD**: automatically run checks when code changes
- **Docker**: run the same pipeline in the same environment
- **Terraform**: describe infrastructure using code

## Project Structure

```text
dataops-ci-cd-assignment/
|-- .github/
|   `-- workflows/
|       `-- ci.yml
|-- data/
|   |-- raw/
|   |   `-- customers.csv
|   `-- processed/
|-- src/
|   `-- etl.py
|-- terraform/
|   `-- main.tf
|-- tests/
|   `-- test_etl.py
|-- Dockerfile
|-- requirements.txt
`-- README.md
```

## What Each Part Does

| File or Folder | Purpose |
| --- | --- |
| `data/raw/customers.csv` | The original input dataset used by the ETL pipeline. |
| `data/processed/` | Stores the cleaned output data after the ETL script runs. |
| `src/etl.py` | Reads the raw CSV, removes rows with missing values, and saves cleaned data. |
| `tests/test_etl.py` | Checks that the processed dataset does not contain null values. |
| `.github/workflows/ci.yml` | Runs the ETL script and tests automatically on GitHub. |
| `Dockerfile` | Builds a container that can run the ETL pipeline in a reproducible environment. |
| `terraform/main.tf` | Demonstrates Infrastructure as Code by creating a simple local file. |
| `requirements.txt` | Lists the Python packages needed to run the project. |

## ETL Pipeline

The ETL script is located in `src/etl.py`.

It has three main steps:

1. **Extract**

   Reads the raw customer data from:

   ```text
   data/raw/customers.csv
   ```

2. **Transform**

   Cleans the dataset by removing rows that contain missing values.

3. **Load**

   Saves the cleaned dataset to:

   ```text
   data/processed/cleaned_customer.csv
   ```

This is a simple example, but it shows an important DataOps idea: pipelines should be small, understandable, repeatable, and testable.

## Setup Instructions

### 1. Clone or Create the Project

If starting from scratch:

```bash
mkdir dataops-ci-cd-assignment
cd dataops-ci-cd-assignment
git init
```

Create the main folders:

```bash
mkdir -p data/raw data/processed src tests terraform .github/workflows
```

If you already have this repository, open the project folder in your terminal.

### 2. Create and Activate a Virtual Environment

On Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## How to Run the ETL Pipeline

Run:

```bash
python src/etl.py
```

Expected result:

```text
ETL process completed successfully.
```

After running the script, check that this file was created:

```text
data/processed/cleaned_customer.csv
```

## How to Run Tests

The test expects the processed file to exist, so run the ETL first:

```bash
python src/etl.py
pytest
```

The test checks that the cleaned dataset has no missing/null values.

Why this matters:

- Tests help prevent broken data pipelines.
- Tests give fast feedback when code changes.
- Tests should pass before code is merged into the main branch.

## GitHub Actions CI

The GitHub Actions workflow is defined in:

```text
.github/workflows/ci.yml
```

It runs automatically when code is pushed or when a pull request is opened.

The workflow:

1. checks out the repository
2. installs Python
3. installs dependencies
4. runs the ETL pipeline
5. runs the tests

This helps reviewers trust that the project still works before accepting changes.

## Docker

Docker makes the project easier to run in the same way on different machines.

Build the Docker image:

```bash
docker build -t dataops-etl .
```

Run the container:

```bash
docker run dataops-etl
```

Expected result:

```text
ETL process completed successfully.
```

In real projects, Docker is useful because data pipelines may need specific versions of Python, libraries, or operating system packages.

## Terraform

Terraform is used here as a simple local Infrastructure as Code example.

Go into the Terraform folder:

```bash
cd terraform
```

Initialize Terraform:

```bash
terraform init
```

Preview the changes:

```bash
terraform plan
```

Apply the changes:

```bash
terraform apply
```

This creates a local file:

```text
terraform/dataops-demo.txt
```

In real-world DataOps projects, Terraform can be used to create cloud storage, databases, compute services, networking, and other infrastructure.

## Assignment Brief

Build a simple DataOps project that demonstrates how DevOps practices can be applied to data engineering workflows.

Your project should include:

- a Python ETL pipeline
- automated tests
- a GitHub Actions CI pipeline
- Docker support
- a simple Terraform example
- a clear README file

You must upload a PDF report to the LMS. The PDF should include:

- your GitHub repository link
- screenshots showing that the ETL script runs successfully
- screenshots showing that tests pass
- screenshots showing the GitHub Actions workflow result
- screenshots showing Docker running the project
- screenshots showing Terraform working

## Suggested Learning Plan

### Week 1: Understand the Concepts

Focus on:

- understanding what DataOps means
- explaining problems in data pipelines
- connecting DevOps ideas to data engineering
- studying simple examples
- preparing for the assignment

The goal for Week 1 is concept clarity.

### Week 2: Build the Project

Focus on:

- building the project step by step
- implementing the ETL script
- writing and running tests
- debugging GitHub Actions
- running the project with Docker
- trying the Terraform example
- preparing the final PDF report

Week 2 should be hands-on and assignment-focused.

## How to Build a Similar Project

To create your own version of this assignment:

1. Choose a small CSV dataset.
2. Place the raw file inside `data/raw/`.
3. Write an ETL script in `src/`.
4. Keep the transformation simple and explainable.
5. Save cleaned output inside `data/processed/`.
6. Add tests that check important data quality rules.
7. Add GitHub Actions so tests run automatically.
8. Add a Dockerfile so the project can run in a container.
9. Add a small Terraform example.
10. Document everything clearly in the README.

## Common Mistakes to Avoid

- Running tests before creating the processed data file.
- Forgetting to install dependencies before running Python files.
- Committing code that works locally but fails in GitHub Actions.
- Using file paths that only work on one computer.
- Making the ETL script too complicated for the assignment.
- Treating this as a production project instead of a learning project.

## Important Note

This repository is for education and practical learning. A real production DataOps project would need more advanced features such as stronger validation, logging, monitoring, security, secrets management, orchestration, cloud infrastructure, and better data quality checks.

For this assignment, the most important goal is to understand the core ideas clearly and show that each part of the project runs successfully.


### github repo link - https://github.com/Thusharkanth/dataops-ci-cd-assignment