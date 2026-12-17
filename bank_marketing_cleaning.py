import pandas as pd
import numpy as np
df = pd.read_csv("bank_marketing.csv")


client = df[['client_id', 'age', 'job', 'marital', 'education', 'credit_default', 'mortgage']]
client['job'] = client['job'].str.replace('.','_')
client['education'] = client['education'].str.replace('.','_').replace('unknown',np.nan)
client['credit_default'] = client['credit_default'].map({
    'yes': 1,
    'no': 0,
    'unknown':0
}).astype(bool)
client['mortgage'] = client['mortgage'].map({
    'yes': 1,
    'no': 0,
    'unknown':0
}).astype(bool)


campaign = df[['client_id', 'number_contacts', 'contact_duration', 'previous_campaign_contacts', 'previous_outcome', 'campaign_outcome','day','month']]

campaign['previous_outcome'] = campaign['previous_outcome'].map({
    'success': 1,
    'failure': 0,
    'nonexistent': 0
}).astype(bool)
campaign['campaign_outcome'] = campaign['campaign_outcome'].map({
    'yes': 1,
    'no': 0,
}).astype(bool)

campaign['year']=2022
campaign['last_contact_date']=pd.to_datetime(
    campaign['day'].astype(str) + '-' +
    campaign['month'] + '-' +
    campaign['year'].astype(str),
    format='%d-%b-%Y'
)
campaign= campaign[['client_id', 'number_contacts', 'contact_duration', 'previous_campaign_contacts', 'previous_outcome', 'campaign_outcome','last_contact_date']]
economics= df[['client_id', 'cons_price_idx', 'euribor_three_months']]

client.to_csv('data\\client.csv', index=False)

campaign.to_csv('data\\campaign.csv', index=False)

economics.to_csv('data\\economics.csv', index=False)

