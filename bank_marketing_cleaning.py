
import pandas as pd
import numpy as np


# ==========================================
# 1. LOAD DATASET
# ==========================================

def load_dataset(filepath):
    """Load the original bank marketing dataset."""
    return pd.read_csv(filepath)


# ==========================================
# 2. CLEANING FUNCTIONS
# ==========================================

def clean_client(df):
    """Clean and extract client information."""

    client = df[
        ['client_id', 'age', 'job', 'marital', 'education',
         'credit_default', 'mortgage']
    ].copy()

    # Clean job and education
    client['job'] = client['job'].str.replace('.', '_', regex=False)

    client['education'] = (
        client['education']
        .str.replace('.', '_', regex=False)
        .replace('unknown', np.nan)
    )

    # Convert credit_default and mortgage to boolean
    for column in ['credit_default', 'mortgage']:
        client[column] = (
            client[column]
            .map({'yes': 1, 'no': 0})
            .astype(bool)
        )

    return client


def clean_campaign(df):
    """Clean and extract campaign information."""

    campaign = df[
        ['client_id', 'number_contacts', 'contact_duration',
         'previous_campaign_contacts', 'previous_outcome',
         'campaign_outcome', 'day', 'month']
    ].copy()

    # Convert campaign outcomes to boolean
    campaign['previous_outcome'] = (
        campaign['previous_outcome']
        .map({'success': 1, 'failure': 0, 'nonexistent': 0})
        .astype(bool)
    )

    campaign['campaign_outcome'] = (
        campaign['campaign_outcome']
        .map({'yes': 1, 'no': 0})
        .astype(bool)
    )

    # Create last contact date
    campaign['year'] = 2022

    campaign['last_contact_date'] = pd.to_datetime(
        campaign['day'].astype(str) + '-' +
        campaign['month'] + '-' +
        campaign['year'].astype(str),
        format='%d-%b-%Y'
    )

    # Remove intermediate columns
    campaign = campaign.drop(columns=['day', 'month', 'year'])

    return campaign


def clean_economics(df):
    """Extract economic indicators."""

    economics = df[
        ['client_id', 'cons_price_idx', 'euribor_three_months']
    ].copy()

    return economics


# ==========================================
# 3. SAVE CLEANED DATASETS
# ==========================================

def save_file(data, name):
    """Save cleaned data to a CSV file."""
    data.to_csv(f'data/{name}.csv', index=False)



# ==========================================
# 4. MAIN FUNCTION
# ==========================================

def main():

    # Load original dataset
    df = load_dataset('bank_marketing.csv')

    # Clean datasets
    client = clean_client(df)
    campaign = clean_campaign(df)
    economics = clean_economics(df)

    # Save cleaned datasets
    save_file(client,'client')
    save_file(campaign,'campaign')
    save_file(economics,'economics')

    print("Data cleaning completed successfully!")


if __name__ == "__main__":
    main()
