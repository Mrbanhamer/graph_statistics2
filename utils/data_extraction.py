import pandas as pd

def extract_data():
    df = pd.read_csv("laptopData.csv", encoding='latin1')
    #print(df.head)
    #print(df.columns)
    return df

if __name__ == "__main__":
    extract_data()