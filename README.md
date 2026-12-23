# Competitive Pricing & Assortment ETL (Python)

## Overview
Automated data-preparation script that transforms raw third-party competitor price exports into a clean, merchandising-ready dataset for SQL volume enrichment and promotional selection.

## What the Pipeline Does
- **Schema Standardization:** Renames raw export columns to a consistent internal schema.
- **Volume & Competitiveness Filtering:** Drops zero-volume items and removes SKUs priced above the competitor benchmark (keeping competitive / lower-priced items).
- **Variance Calculation:** Adds a price-gap percentage column directly next to the comparison fields.
- **Category Mapping:** Consolidates granular source categories into standardized reporting buckets via a configurable mapping dictionary.
- **Prioritization:** Sorts remaining SKUs in descending order by volume to surface hero candidates for downstream SQL analysis and promo proposals.

## Stack
- Python (`pandas`, `numpy`, `openpyxl`)

## Downstream Workflow
1. Raw export ingestion & formatting (this script)
2. SQL join with sales volume / margin tables
3. Merchandising & promotional shortlisting
