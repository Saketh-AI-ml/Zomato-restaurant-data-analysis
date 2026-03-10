import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
#loading the dataset
df = pd.read_csv("zomato.csv")
print("Dataset Shape:", df.shape)
print("\nColumns:\n", df.columns)
print("\nDataset Info:")
print(df.info())
print("\nFirst 5 rows:")
print(df.head())
#data understanding 
print("Total Restaurants:", df["name"].nunique())
print("Total Cities:", df["listed_in(city)"].nunique())
print("Total Cuisines:", df["cuisines"].nunique())
print("Numerical Columns:",
      df.select_dtypes(include="number").columns)
print("Categorical Columns:",
      df.select_dtypes(include="object").columns)
#handling the missing values
missing_values = [
    "N/A","NAN","ERROR","error",
    "?","unknown","UNKNOWN","na",
    "Null","null","NULL","-"
]

df.replace(missing_values, np.nan, inplace=True)
print("Missing values:\n", df.isnull().sum())
#cleaning the rating column
df["rate"] = df["rate"].str.replace("/5", "")
df["rate"] = df["rate"].replace("NEW", np.nan)
df["rate"] = pd.to_numeric(df["rate"], errors="coerce")
df["rate"] = df["rate"].fillna(df["rate"].mean())
#cleaning the cost column
df["approx_cost(for two people)"] = df["approx_cost(for two people)"].astype(str)
df["approx_cost(for two people)"] = df["approx_cost(for two people)"].str.replace(",", "")
df["approx_cost(for two people)"] = pd.to_numeric(
    df["approx_cost(for two people)"], errors="coerce"
)
df["approx_cost(for two people)"] = df["approx_cost(for two people)"].fillna(
    df["approx_cost(for two people)"].mean()
)
#cleaning the phone column
df["phone"] = df["phone"].astype(str)
df["phone"] = df["phone"].str.replace("\r\n", ",")
df["phone"] = df["phone"].str.replace(" ", "")
#cleaning the remaining  column
df["location"] = df["location"].fillna(df["location"].mode()[0])
df["rest_type"] = df["rest_type"].fillna(df["rest_type"].mode()[0])
df["dish_liked"] = df["dish_liked"].fillna("Not Available")
df["cuisines"] = df["cuisines"].fillna(df["cuisines"].mode()[0])
#removing the duplicates from dataset
print("Before removing duplicates:", df.shape)
df = df.drop_duplicates()
print("After removing duplicates:", df.shape)
#renaming the columns names for better understanding
df.rename(columns={
    "name": "restaurant_name",
    "rate": "rating",
    "reviews_list": "reviews",
    "listed_in(city)": "cities"
}, inplace=True)
#some features from dataset
def cost_category(cost):
    if cost <= 300:
        return "Budget"
    elif cost <= 700:
        return "Mid Range"
    elif cost <= 1500:
        return "Premium"
    else:
        return "Luxury"

df["cost_category"] = df["approx_cost(for two people)"].apply(cost_category)
#rating column feature
def rating_category(rating):
    if rating <= 2.5:
        return "Poor"
    elif rating <= 3.5:
        return "Average"
    elif rating <= 4.2:
        return "Good"
    else:
        return "Excellent"

df["rating_category"] = df["rating"].apply(rating_category)
#drawing the graph to count the number of cities
plt.figure(figsize=(10,5))
sns.countplot(x="cities",data=df)
plt.xticks(rotation=90)
plt.title("Restaurants per City")
plt.show()
#drawing the graph to find numerical average
sns.boxplot(x="online_order", y="rating", data=df)
plt.title("Online Delivery vs Rating")
plt.show()
#drawing the graph to find the relationship between two columns
sns.scatterplot(
    x="approx_cost(for two people)",
    y="rating",
    data=df
)
plt.title("Cost vs Rating")
plt.show()
#counting the top cuisines
top_cuisines = df["cuisines"].value_counts().head(10)
sns.barplot(
    x=top_cuisines.values,
    y=top_cuisines.index
)
plt.title("Top 10 Cuisines")
plt.show()
#graph shows how much data spread at each range
sns.histplot(df["rating"], bins=30, kde=True)
plt.title("Rating Distribution")
plt.savefig("rating.png",dpi=300)
plt.show()
#finding the relationship between multiple columns
numeric_cols = [
    "votes",
    "rating",
    "approx_cost(for two people)"
]
corr = df[numeric_cols].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("figuring.png",dpi=300)
plt.show()
sns.pairplot(df[numeric_cols])
plt.savefig("relation.png",dpi=300)
plt.show()
df.to_csv("zomatorestaurant_cleaneddataset.csv", index=False)