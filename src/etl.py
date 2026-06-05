import pandas as pd
import os


def extract():

    df = pd.read_csv("data/raw/customers.csv")
    return df


def transform(df):
    cleaned_df = df.dropna()
    return cleaned_df


# def transform(df):
#     cleaned_df = df
#     return cleaned_df

def load(df):

    os.makedirs("data/processed", exist_ok=True)
    df.to_csv("data/processed/cleaned_customer.csv", index=False)


def main():
    df = extract()
    cleaned_df = transform(df)
    load(cleaned_df)

    print("ETL process completed successfully.")


if __name__ == "__main__":
    main()
