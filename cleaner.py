"""
CSV Cleaner CLI Tool
Author: Sameer
Date: Sep 14, 2025

This tool cleans CSV files:
- Drops rows with null values
- Converts all text to lowercase
- Strips extra spaces
"""

import pandas as pd
import argparse

def clean_csv(input_file, output_file):
    # Load CSV (using the argument instead of hardcoding path)
    df = pd.read_csv(input_file)

    # Drop rows with nulls
    df = df.dropna()

    # Convert all string columns to lowercase + strip spaces
    for col in df.select_dtypes(include=["object"]).columns:
        df[col] = df[col].str.lower().str.strip()

    # Save cleaned CSV
    df.to_csv(output_file, index=False)
    print(f"✅ Cleaned CSV saved to {output_file}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CSV Cleaner Tool")
    parser.add_argument("input", help="Input CSV file path")
    parser.add_argument("output", help="Output cleaned CSV file path")
    args = parser.parse_args()

    clean_csv(args.input, args.output)

