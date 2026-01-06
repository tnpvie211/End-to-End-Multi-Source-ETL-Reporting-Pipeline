# Project Overview
This project implements an end-to-end enterprise ETL and reporting system for insurance operations. 
It ingests data from multiple internal sources, standardizes schemas, maintains historical snapshots, validates data quality, and generates automated analytical and regulatory reports.
The platform supports claims, revenue, policies, users, partners, HR, and compliance analytics, enabling scalable and auditable insurance data workflows.

## ETL Data Pipeline
Source Systems
(ES, PostgreSQL, MongoDB, APIs, Files)
-> Incremental Crawling & Extraction
-> Staging Layer (Snapshots & History)
-> Data Validation & Auditing
-> Reporting & Analytics

## Data Sources
- Elasticsearch: Claims, policies, user activity indexes
- PostgreSQL / MySQL: Core transactional insurance systems
- MongoDB: Policy and insured-object documents
- Internal APIs: Claim files, images, metadata
- File systems: Claim images, documents, watermark validation

## Tools & Technologies
- Language: Python
- Databases: PostgreSQL, MySQL, MongoDB
- Search Engine: Elasticsearch
- ORM & Migration: SQLAlchemy
- Logging & Monitoring: Logstash

## Project Workflow
1. Data Ingestion & Crawling
  - Incremental data extraction by time range
  - Multi-source ingestion (ES, SQL, NoSQL, APIs)
  - Snapshot-based historical tracking
  - Claim file and image crawling with watermark validation

2. Staging & Transformation
  - Standardized staging schemas
  - Claim merging and deduplication
  - Historical and snapshot tables
  - Policy, endorsement, partner, HR, and department staging

3. Schema Migration
  - Automated schema migration using SQLAlchemy
  - Version-controlled data models
  - Safe deployment across environments

4. Data Quality & Auditing
  - Revenue (Doanh Thu) validation checks
  - Claims vs revenue reconciliation
  - Historical consistency checks
  - Logstash-based monitoring and logging

5. Reporting & Analytics
  - Claims handling and settlement reports (HSBT)
  - Revenue history and financial reports
  - Policy lifecycle and endorsement analysis
  - Partner, HR, and department performance analytics

