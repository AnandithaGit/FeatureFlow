# Architecture

To be completed as the implementation is built.

Planned flow:

Raw transaction dataset
-> ingestion
-> validation and preprocessing
-> feature engineering
-> Feast feature store (offline and online retrieval)
-> point-in-time training dataset
-> model training and evaluation
-> MLflow experiment tracking
-> FastAPI prediction endpoint
-> monitoring and runbook

The initial development environment is local. Hosted services will be added only where they provide a meaningful cloud component and can be used within a verified free tier.
