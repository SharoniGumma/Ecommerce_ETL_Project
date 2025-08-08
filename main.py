from etl.Extract import extract_from_csv
from etl.Transform import transform 

def run_etl():
    df_raw = extract_from_csv('Data/orders.csv')
    print("✅ Data Extracted")
    print(df_raw)

    df_clean = transform(df_raw)
    print("✅ Data Transformed")
    print(df_clean)


if __name__ == "__main__":
    run_etl()
    