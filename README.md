# Bank Marketing Data Cleaning

## Project Overview

This project focuses on cleaning and preparing a bank marketing dataset using Python and Pandas.

The original dataset was transformed into three separate datasets: client information, campaign details, and economic indicators. The goal was to improve data quality, ensure consistent data types, handle missing values, and prepare the data for further analysis.

## Tools & Libraries

- **Python**
- **Pandas** – Data manipulation and cleaning.
- **NumPy** – Handling missing values.

## Data Cleaning

The original dataset was divided into three DataFrames:

### 1. Client Dataset (`client.csv`)

Contains information about bank clients.

Cleaning operations:
- Replaced dots (`.`) with underscores (`_`) in the `job` and `education` columns.
- Replaced `"unknown"` values in the `education` column with missing values (`NaN`).
- Converted `credit_default` and `mortgage` values from `"yes"` / `"no"` into Boolean values.

### 2. Campaign Dataset (`campaign.csv`)

Contains information about marketing campaign interactions and outcomes.

Cleaning operations:
- Converted `previous_outcome` values into Boolean values (`success` → `True`, other outcomes → `False`).
- Converted `campaign_outcome` values from `"yes"` / `"no"` into Boolean values.
- Created a `year` column with the value `2022`.
- Combined `day`, `month`, and `year` into a new `last_contact_date` column.
- Converted the resulting dates into Pandas datetime format.

### 3. Economics Dataset (`economics.csv`)

Contains economic indicators associated with the marketing campaign.

Selected the following columns:
- `client_id`
- `cons_price_idx`
- `euribor_three_months`

## Project Output

Three cleaned CSV files were generated:

- `client.csv`
- `campaign.csv`
- `economics.csv`

All output files were exported without DataFrame indexes.

## Skills Demonstrated

- Data selection and extraction.
- Handling missing values.
- String manipulation and replacement.
- Mapping categorical values.
- Data type conversion.
- Datetime creation and manipulation.
- Writing reusable Python functions.
- Exporting DataFrames to CSV files.