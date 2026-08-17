import pandas as pd

def load_data():
    try:
        df = pd.read_csv("housing.csv")
        return df
    except FileNotFoundError:
            print("File not found.")
            return None
    
df = load_data()

def clean_data(df):
    median_bedrooms = df["total_bedrooms"].median()
    df["total_bedrooms"] = df["total_bedrooms"].fillna(median_bedrooms)
    df = pd.get_dummies(df, columns=['ocean_proximity'], drop_first=True)
    return df
df = clean_data(df)
df.to_csv("clean_orders.csv", index=False)
print("Cleaned data saved!")