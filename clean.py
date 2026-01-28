import pandas as pd
import sys

def main():
    if len(sys.argv) != 4:
        print("Error: Please provide exactly 3 arguments!")
        print("Usage: python3 clean.py <input1> <input2> <output>")
        print("Example: python3 clean.py respondent_contact.csv respondent_other.csv cleaned_data.csv")
        sys.exit(1)

    input1 = sys.argv[1]
    input2 = sys.argv[2]
    output = sys.argv[3]

    try:
        contact_df = pd.read_csv(input1)
        other_df = pd.read_csv(input2)

        merged_df = pd.merge(contact_df, other_df, left_on="respondent_id", right_on="id", how="inner").drop(columns=["id"])
        cleaned_df = merged_df.dropna()
        filtered_df = cleaned_df[~cleaned_df["job"].str.contains("insurance", case=False, na=False)]

        target_columns = ["respondent_id", "name", "address", "phone", "job", "company", "birthdate"]
        final_df = filtered_df[target_columns]

        if len(final_df) != 172 or len(final_df.columns) != 7:
            print(f"Warning: Output data has {len(final_df)} rows and {len(final_df.columns)} columns (expected 172 rows, 7 columns)")
        else:
            print("✅ Data check passed: 172 rows, 7 columns")

        final_df.to_csv(output, index=False)
        print(f"✅ Success! Cleaned data saved to: {output}")
        print(f"Output file shape: {final_df.shape} (rows, columns)")

    except FileNotFoundError as e:
        print(f"Error: File not found - {e}")
        sys.exit(1)
    except KeyError as e:
        print(f"Error: Missing column in CSV file - {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()