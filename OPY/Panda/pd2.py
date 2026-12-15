import pandas as pd
from pathlib import Path

csv_path = Path(__file__).with_name("data.csv")
df = pd.read_csv(csv_path)
print(df.head(5))

print(df.describe())

#Handling Missing values

print(df[df.isnull().any(axis=1)])

df.fillna(0)
print(df[df.isnull().any(axis=1)])


#using .apply() we can apply any kind of operations 


## Data aggregating and grouping

grouped_mean = df.groupby('Product Name')['Units Sold'].mean() # use .agg to aggregate multiple aggregate functions 
print(f'grouped mean is :- {grouped_mean}')


#merging and joining df's

df1 = pd.DataFrame