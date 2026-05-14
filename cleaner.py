import pandas as pd

df = pd.read_csv("books.csv")

print("Before Cleaning:")
print(df.shape)

df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

print("\nAfter Cleaning:")
print(df.shape)

df.to_csv("cleaned_books.csv", index=False)

print("\n✅ Cleaning completed")
