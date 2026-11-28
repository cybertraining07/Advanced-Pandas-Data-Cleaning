

\# Advanced Pandas Data Cleaning and Business Analysis



\## Project Overview



This project demonstrates an end-to-end data cleaning, validation, transformation, and business analysis workflow using Python and Pandas.



The project uses simulated sales order, customer, and product datasets containing realistic data-quality problems.



The objective is to transform raw business data into reliable analytical datasets while preserving an auditable record of cleaning decisions.



\## Technologies Used



\- Python

\- Pandas

\- NumPy (where applicable)

\- CSV data processing

\- Automated testing with Python assertions

\- PowerShell

\- Matplotlib (in the broader portfolio project)



\## Project Structure



```text

advanced\_assessment/

│

├── data/

│   ├── orders.csv

│   ├── customers.csv

│   └── products.csv

│

├── output/

│   ├── cleaned\_orders.csv

│   ├── quarantined\_orders.csv

│   ├── review\_orders.csv

│   ├── overall\_sales.csv

│   ├── product\_sales.csv

│   ├── regional\_sales.csv

│   ├── product\_summary.csv

│   ├── regional\_summary.csv

│   └── audit\_log.csv

│

├── generate\_advanced\_data.py

├── inspect\_advanced\_data.py

├── diagnose\_advanced\_data.py

├── test\_date\_conversion.py

├── clean\_advanced\_orders.py

├── test\_advanced\_cleaning.py

└── README.md

```



\## Data Quality Challenges



The source datasets contain several realistic problems:



\- Exact duplicate order records.

\- Missing order quantities.

\- Missing discount values.

\- Negative quantities.

\- Negative unit prices.

\- Discounts exceeding 100%.

\- Mixed date formats.

\- Unknown product references.

\- Unknown customer references.

\- Customers without corresponding orders.



\## Data Cleaning Decisions



| Issue | Treatment |

|---|---|

| Duplicate order 3018 | Removed exact duplicate |

| Missing quantity, order 3006 | Quarantined |

| Missing discount, order 3007 | Flagged for review |

| Unknown product P99, order 3013 | Retained in overall sales; excluded from product reporting |

| Unknown customer C99, order 3014 | Retained in overall sales; excluded from regional reporting |

| Negative quantity, order 3015 | Quarantined |

| Discount of 120%, order 3016 | Quarantined |

| Negative unit price, order 3017 | Quarantined |



No missing discount was silently replaced with zero. Financially significant anomalies were flagged or quarantined rather than automatically corrected.



\## Data Processing Workflow



\### 1. Data loading and inspection



Loaded the CSV datasets using Pandas and examined:



\- Data types.

\- Missing values.

\- Duplicate records.

\- Numeric ranges.

\- Invalid business values.



\### 2. Date standardization



Handled ISO and day-first date formats separately to avoid incorrect date interpretation.



\### 3. Data validation



Applied business rules to identify invalid quantities, prices, discounts, and dates.



\### 4. Data merging



Joined orders with customer and product reference tables.



Used merge validation to enforce many-to-one relationships and identify unmatched records.



\### 5. Revenue calculations



Calculated gross and net revenue using:



```python

gross\_revenue = quantity \* unit\_price



net\_revenue = gross\_revenue \* (1 - discount)

```



Only valid completed transactions were included in the validated completed-sales dataset.



\### 6. Business reporting



Generated:



\- Product-level sales summaries.

\- Regional revenue summaries.

\- Overall validated sales.

\- Separate product and regional reporting datasets.



\### 7. Auditability



Created an audit log containing cleaning status, cleaning reasons, reference matching results, and revenue inclusion status.



\### 8. Automated testing



Developed an automated test script to validate record counts, business rules, reporting exclusions, duplicate removal, and financial calculations.



\## Final Results



| Metric | Result |

|---|---:|

| Original records | 20 |

| Exact duplicates removed | 1 |

| Records after deduplication | 19 |

| Valid records | 14 |

| Quarantined records | 4 |

| Records requiring review | 1 |

| Validated completed-sales records | 12 |

| Overall validated revenue | $12,462.50 |

| Product-reporting revenue | $11,462.50 |

| Regional-reporting revenue | $12,177.50 |



\## Automated Test Results



The project includes 32 automated data-quality tests.



All 32 tests passed.



The tests verify:



\- Expected output files exist.

\- Record counts are correct.

\- Invalid records are quarantined.

\- Missing discounts require review.

\- Unknown products and customers are excluded from the appropriate reports.

\- Duplicate records are removed.

\- Cancelled and returned orders are excluded from completed-sales revenue.

\- Revenue calculations match expected results.

\- Reporting datasets contain no duplicate order IDs.



Run the tests with:



```powershell

python test\_advanced\_cleaning.py

```



\## How to Run the Project



\### 1. Install dependencies



```powershell

pip install pandas

```



\### 2. Generate the sample datasets



```powershell

python generate\_advanced\_data.py

```



\### 3. Inspect the datasets



```powershell

python inspect\_advanced\_data.py

```



\### 4. Run the cleaning pipeline



```powershell

python clean\_advanced\_orders.py

```



\### 5. Run automated tests



```powershell

python test\_advanced\_cleaning.py

```



\## Key Skills Demonstrated



\- Advanced Pandas data manipulation.

\- Data-quality investigation.

\- Missing-value handling.

\- Duplicate detection.

\- Date and data-type standardization.

\- Conditional filtering.

\- Data merging and relationship validation.

\- GroupBy aggregation.

\- Business-rule implementation.

\- Financial calculations.

\- Audit logging.

\- Automated testing and quality assurance.



\## Project Purpose



This project was developed as a practical demonstration of Pandas skills relevant to data annotation, data preparation, business analytics, and AI data-quality evaluation workflows.



The datasets are simulated and do not represent real customer transactions.



