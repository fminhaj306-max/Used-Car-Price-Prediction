
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
df = pd.read_csv("data/used_cars.csv", encoding="latin1")

os.makedirs("eda_outputs", exist_ok=True)

print("\n--- FIRST 5 ROWS ---")
print(df.head())

print("\n--- LAST 5 ROWS ---")
print(df.tail())

print("\n--- RANDOM SAMPLE ---")
print(df.sample(min(5, len(df))))

print("\n--- SHAPE ---")
print(df.shape)

print("\n--- COLUMNS ---")
print(df.columns.tolist())

print("\n--- DATA TYPES AND INFO ---")
df.info()

print("\n--- STATISTICAL SUMMARY ---")
print(df.describe(include="all"))

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())

print("\n--- UNIQUE VALUES ---")
print(df.nunique())

# Separate numeric and categorical columns
numeric = df.select_dtypes(include="number")
categorical = df.select_dtypes(include="object")

print("\n--- NUMERIC COLUMNS ---")
print(numeric.columns.tolist())

print("\n--- CATEGORICAL COLUMNS ---")
print(categorical.columns.tolist())

# Value counts for first categorical column
if len(categorical.columns) > 0:
    col = categorical.columns[0]
    print("\n--- VALUE COUNTS:", col, "---")
    print(df[col].value_counts().head(10))

# Correlation between numeric columns
if len(numeric.columns) > 1:
    print("\n--- CORRELATION ---")
    print(numeric.corr())

# Histogram
if len(numeric.columns) > 0:
    col = numeric.columns[0]
    plt.figure()
    df[col].dropna().hist()
    plt.title("Histogram of " + col)
    plt.xlabel(col)
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig("eda_outputs/histogram.png")
    plt.close()

# Bar chart
if len(categorical.columns) > 0:
    col = categorical.columns[0]
    plt.figure()
    df[col].value_counts().head(10).plot(kind="bar")
    plt.title("Top 10 Values of " + col)
    plt.xlabel(col)
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig("eda_outputs/bar_chart.png")
    plt.close()

# Scatter plot
if len(numeric.columns) > 1:
    plt.figure()
    plt.scatter(numeric.iloc[:, 0], numeric.iloc[:, 1])
    plt.xlabel(numeric.columns[0])
    plt.ylabel(numeric.columns[1])
    plt.title("Scatter Plot")
    plt.tight_layout()
    plt.savefig("eda_outputs/scatter_plot.png")
    plt.close()

print("\nEDA COMPLETED SUCCESSFULLY!")
print("Graphs saved in eda_outputs folder.")

# 1. Missing values check
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 2. Duplicate values check
print("\n--- DUPLICATES ---")
print(df.duplicated().sum())

# 3. Remove duplicate rows
df = df.drop_duplicates()

# 4. Fill missing numerical values with median
num_cols = df.select_dtypes(include="number").columns
for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

# 5. Fill missing categorical values with mode
cat_cols = df.select_dtypes(include="object").columns
for col in cat_cols:
    if df[col].isnull().any() and not df[col].mode().empty:
        df[col] = df[col].fillna(df[col].mode()[0])

# 6. Check missing values after cleaning
print("\n--- MISSING VALUES AFTER CLEANING ---")
print(df.isnull().sum())

# 7. LOC and ILOC
print("\n--- LOC EXAMPLE ---")
print(df.loc[0:4])

print("\n--- ILOC EXAMPLE ---")
print(df.iloc[0:5, 0:3])

# 8. Value counts
if len(cat_cols) > 0:
    print("\n--- VALUE COUNTS ---")
    print(df[cat_cols[0]].value_counts().head(10))

# 9. Sorting
if len(num_cols) > 0:
    print("\n--- SORTED DATA ---")
    print(df.sort_values(by=num_cols[0], ascending=False).head())

# 10. GroupBy and Aggregation
if len(cat_cols) > 0 and len(num_cols) > 0:
    print("\n--- GROUP BY ANALYSIS ---")
    print(df.groupby(cat_cols[0])[num_cols[0]].agg(["mean", "min", "max", "count"]))

# 11. Correlation
if len(num_cols) > 1:
    print("\n--- CORRELATION ---")
    print(df[num_cols].corr())

# 12. Save cleaned dataset
df.to_csv("eda_outputs/cleaned_used_cars.csv", index=False)

print("\nDATA CLEANING COMPLETED!")

# FILTERING CONCEPTS

print("\n--- FILTERING DATA ---")

# 1. Filter using condition
if len(num_cols) > 0:
    col = num_cols[0]
    print(df[df[col] > df[col].median()].head())

# 2. AND condition
if len(num_cols) > 1:
    print(df[(df[num_cols[0]] > df[num_cols[0]].median()) &
             (df[num_cols[1]] > df[num_cols[1]].median())].head())

# 3. OR condition
if len(num_cols) > 1:
    print(df[(df[num_cols[0]] > df[num_cols[0]].median()) |
             (df[num_cols[1]] > df[num_cols[1]].median())].head())

# 4. Between
if len(num_cols) > 0:
    col = num_cols[0]
    print(df[df[col].between(df[col].min(), df[col].median())].head())

# 5. Reset index
print(df.reset_index(drop=True).head())

# 6. Convert data type example
if len(num_cols) > 0:
    print(df[num_cols[0]].astype(float).dtype)

# 7. Create a new column
if len(num_cols) > 0:
    df["Analysis_Value"] = df[num_cols[0]] * 2

# ADDITIONAL GRAPHS

# Line Graph
if len(num_cols) > 0:
    plt.figure()
    plt.plot(df[num_cols[0]].dropna().head(50))
    plt.title("Line Graph")
    plt.xlabel("Record Number")
    plt.ylabel(num_cols[0])
    plt.grid()
    plt.tight_layout()
    plt.savefig("eda_outputs/line_graph.png")
    plt.close()

# Histogram for all numeric columns
for col in num_cols:
    plt.figure()
    plt.hist(df[col].dropna(), bins=15)
    plt.title("Distribution of " + col)
    plt.xlabel(col)
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig("eda_outputs/" + str(col) + "_histogram.png")
    plt.close()

print("\nALL FILTERING AND EXTRA GRAPHS COMPLETED!")
print("\nFINAL DATASET COLUMNS:")
print(df.columns.tolist())

# CAR PRICE SPECIFIC ANALYSIS

print("\n--- AVERAGE CAR PRICE ---")
print(df["Price"].mean())

print("\n--- HIGHEST CAR PRICE ---")
print(df["Price"].max())

print("\n--- LOWEST CAR PRICE ---")
print(df["Price"].min())

print("\n--- BRAND WISE AVERAGE PRICE ---")
print(df.groupby("Brand")["Price"].mean().sort_values(ascending=False))

print("\n--- FUEL TYPE COUNTS ---")
print(df["Fuel"].value_counts())

print("\n--- YEAR WISE AVERAGE PRICE ---")
print(df.groupby("Year")["Price"].mean())

# 1. Brand-wise price graph
plt.figure(figsize=(10, 5))
df.groupby("Brand")["Price"].mean().sort_values().plot(kind="bar")
plt.title("Average Price by Car Brand")
plt.xlabel("Brand")
plt.ylabel("Average Price")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("eda_outputs/brand_price.png")
plt.close()

# 2. Mileage vs Price scatter plot
plt.figure()
plt.scatter(df["KMs Driven"], df["Price"])
plt.title("Mileage vs Car Price")
plt.xlabel("KMs Driven")
plt.ylabel("Price")
plt.tight_layout()
plt.savefig("eda_outputs/mileage_price.png")
plt.close()

# 3. Fuel type pie chart
plt.figure()
df["Fuel"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Cars by Fuel Type")
plt.ylabel("")
plt.tight_layout()
plt.savefig("eda_outputs/fuel_pie.png")
plt.close()

# 4. Correlation heatmap
import matplotlib.pyplot as plt

corr = df.select_dtypes(include="number").corr()

plt.figure(figsize=(8, 6))
plt.imshow(corr, cmap="coolwarm")
plt.colorbar()
plt.xticks(range(len(corr.columns)), corr.columns, rotation=45)
plt.yticks(range(len(corr.columns)), corr.columns)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("eda_outputs/correlation_heatmap.png")
plt.close()

print("\nCAR PRICE ANALYSIS COMPLETED!")

print("\n========== EDA CONCLUSION ==========")

print("1. Dataset contains used car information.")
print("2. Different car brands were analyzed.")
print("3. Average, highest and lowest prices were calculated.")
print("4. Fuel types and car conditions were examined.")
print("5. Missing values and duplicate records were checked.")
print("6. Numerical relationships were studied using correlation.")
print("7. Graphs were created to understand car price patterns.")

print("\nEDA PROJECT COMPLETED SUCCESSFULLY!")

