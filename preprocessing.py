import pandas as pd

def clean_dataset(input_path, output_path):
    df = pd.read_csv(input_path)

    df.drop_duplicates(inplace=True)
    df.fillna("unknown", inplace=True)

    text_cols = [
        "Target_Business_Type",
        "Price_Category",
        "Language_Support",
        "Location_Area"
    ]

    for col in text_cols:
        df[col] = df[col].str.lower().str.strip()

    df.to_csv(output_path, index=False)
    print("Dataset cleaned successfully!")

if __name__ == "__main__":
    clean_dataset(
        "data/raw_services.csv",
        "data/cleaned_services.csv"
    )