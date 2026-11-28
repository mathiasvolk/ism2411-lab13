# --- Self-Reflection Questions ---

"""
1) A boolean filter allows you to select specific rows frm a data set based on conditions you define. It evaluates each row as True or False, and returns the rows that meet the specified conditions.
2) df["revenue"] returns a Series, while df[["revenue"]] returns a DataFrame. If I want to perform calculations on a single column, a Series is useful. If I want a table or will select multiple columns later, a DataFrame is better.
3) Pandas allows you to process and analyze thousands of rows with reusable code. Instead of manually doing all the work in excel, you write one script and apply it to everything. 


"""




import pandas as pd

# --- Exercise 1 ---

df = pd.read_csv("data/retail_sales.csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)
print()

# --- Exercise 2 ---

south = df[df['region']=='South']

print(len(south))
print(south.head())
print()

# --- Exercise 3 ---

top_5 = df.sort_values('revenue',ascending=False).head(5)

print(top_5)
print()

# --- Exercise 4 ----

big_south = df[(df['region'] == 'South') & (df['revenue']>1000)]

print(len(big_south))
print(big_south.head())

# --- Exercise 5 ---

df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())
print(df['per_unit'].mean())

# --- Exercise 6 --- 
print(df['region'].unique())
print(df['region'].value_counts())

# --- Exercise 7 ---

selected = df[['region','product','revenue']]

print(selected.shape)
print(selected.head())

# --- Exercise 8 ---

df.to_csv('data/explored.csv',index=False)

print()
print("File Saved Succesfully!")


