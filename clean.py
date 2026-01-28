import pandas as pd

contact_df = pd.read_csv("respondent_contact.csv")
other_df = pd.read_csv("respondent_other.csv")

merged_df = pd.merge(contact_df, other_df, left_on="respondent_id", right_on="id", how="inner")
merged_df = merged_df.drop(columns=["id"])

cleaned_df = merged_df.dropna()

filtered_df = cleaned_df[~cleaned_df["job"].str.contains("insurance", case=False, na=False)]

filtered_df.to_csv("cleaned_respondents.csv", index=False)

print("Cleaning completed! Data saved as cleaned_respondents.csv")