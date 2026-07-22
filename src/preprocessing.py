import os
import pandas as pd

csv_path = os.path.join(
    os.path.dirname(__file__) ,
    ".." ,
    "dataset" ,
    "AmesHousing.csv"
)

df = pd.read_csv(csv_path)

none_cols = [
    "Pool QC" ,
    "Fence" ,
    "Misc Feature" ,
    "Garage Type" ,
    "Garage Finish" ,
    "Garage Qual" ,
    "Garage Cond" ,
    "Fireplace Qu" ,
    "Bsmt Qual" ,
    "Bsmt Cond" ,
    "Bsmt Exposure" ,
    "BsmtFin Type 1" ,
    "BsmtFin Type 2" ,
    "Alley" ,
    "Mas Vnr Type"
]

zero_cols = [
    "Garage Yr Blt" ,
    "Garage Cars" ,
    "Garage Area", 
    "Bsmt Full Bath" ,
    "Bsmt Half Bath" ,
    "Mas Vnr Area"
]

for col in none_cols :
    df[col] = df[col].fillna("None")

for col in zero_cols :
    df[col] = df[col].fillna(0)

df = df.dropna(subset = ["Electrical" , "BsmtFin SF 1" , "BsmtFin SF 2" , "Bsmt Unf SF" , "Total Bsmt SF"])

df["Lot Frontage"] = df["Lot Frontage"].fillna(df["Lot Frontage"].median())

print(df.duplicated().sum())