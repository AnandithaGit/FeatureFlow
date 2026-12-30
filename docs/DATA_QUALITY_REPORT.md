
# Data Quality Assessment

## Dataset
UCI Online Retail Dataset

- Original records: 541,909
- Columns: 8
- Unique customers: 4,372
- Unique invoices: 25,900

## Identified Issues

| Issue | Count |
|---|---:|
| Missing CustomerID | 135,080 |
| Missing Description | 1,454 |
| Duplicate rows | 5,268 |
| Cancelled invoices | 9,288 |
| Negative quantities | 10,624 |
| Zero/negative prices | 2,517 |

## Initial Cleaning Decisions

1. Preserve the original raw dataset.
2. Exclude cancelled invoices from purchase modelling.
3. Handle non-cancelled negative quantities as returns.
4. Exclude non-positive prices from sales calculations.
5. Exclude records without CustomerID from customer-level modelling.
6. Remove exact duplicate records.
7. Retain missing descriptions where other required fields are valid.

## Important Note

Cleaning rules will be validated during preprocessing.
Raw data will never be overwritten.
