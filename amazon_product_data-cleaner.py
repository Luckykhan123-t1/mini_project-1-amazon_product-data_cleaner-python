df= pd.read_excel(r"C:\Users\Hp\Downloads\amazon_products_dirty.xlsx")
data_before = df.copy()

print(df.head())

# Detect missing values
print(df.isnull().sum())

# Clean all columns

df["Product_ID"] = df["Product_ID"].bfill()
df["Price"] = df["Price"].str.replace(",", "")
df["Price"] = df["Price"].str.replace("₹", "")
df["Price"] = df["Price"].astype(float)
df["Price"] = df["Price"].round(2)
df["Price"] = df["Price"].fillna(df["Price"].mean())
df["Rating"] = df["Rating"].str.replace("out of 5", "")
df["Rating"] = df["Rating"].str.replace("stars", "")
df["Rating"] = df["Rating"].astype(float)
df["Rating"] = df["Rating"].fillna(df["Rating"].median())
df["Review_Count"] = df["Review_Count"].fillna(0)

print(df.head)
df.to_excel(r"C:\Users\Hp\Downloads\amazon_products_cleaned.xlsx")


print(df.isnull().sum())
print(data_before.isnull().sum())