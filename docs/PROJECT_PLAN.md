# Project Plan

## Objective
Predict whether a customer will make another purchase within the next 30 days using historical transaction data.

## Initial feature candidates
- Recency: days since the customer's most recent purchase at the observation date
- Frequency: number of purchases in the historical window
- Monetary: total spend in the historical window
- Average order value
- Average purchase interval
- Product diversity

## Critical modelling rule
Features must only use information available on or before the observation date. Labels must be derived from the future 30-day window. Keep the time split explicit to avoid leakage.

## Delivery stages
1. Problem framing and dataset inspection
2. Ingestion and data validation
3. Baseline model
4. Architecture and data contracts
5. Feature store and training pipeline
6. Evaluation and tests
7. API, deployment attempt, and monitoring
8. Documentation and demo evidence
