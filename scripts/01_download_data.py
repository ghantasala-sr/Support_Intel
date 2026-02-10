from datasets import load_dataset
import pandas as pd
import uuid
import os

os.makedirs('data', exist_ok=True)

print("Downloading dataset from Hugging Face...")

# Load the multi-language 20k file
ds = load_dataset(
    "Tobi-Bueck/customer-support-tickets",
    data_files="dataset-tickets-multi-lang-4-20k.csv",
    split="train"
)

df = ds.to_pandas()

print(f"Downloaded {len(df)} tickets")
print(f"Columns: {df.columns.tolist()}")

# Add unique ticket IDs
df['ticket_id'] = [f"TKT-{uuid.uuid4().hex[:8].upper()}" for _ in range(len(df))]

# Rename 'type' to 'ticket_type' if exists
if 'type' in df.columns:
    df = df.rename(columns={'type': 'ticket_type'})

# Define desired columns
desired_columns = [
    'ticket_id', 'subject', 'body', 'answer', 'ticket_type',
    'queue', 'priority', 'language',
    'tag_1', 'tag_2', 'tag_3', 'tag_4', 'tag_5', 'tag_6', 'tag_7', 'tag_8'
]

# Add missing columns with None
for col in desired_columns:
    if col not in df.columns:
        df[col] = None

# Select and reorder columns that exist
final_columns = [col for col in desired_columns if col in df.columns]
df = df[final_columns]

# Add any still-missing columns
for col in desired_columns:
    if col not in df.columns:
        df[col] = None

# Final reorder
df = df[desired_columns]

# Save
df.to_csv('data/tickets.csv', index=False)
print(f"\n✓ Saved data/tickets.csv ({len(df)} rows)")

# Preview
print(f"\nSample data:")
print(df.head(2).to_string())