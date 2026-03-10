# Zomato-restaurant-data-analysis
Exploratory Data Analysis (EDA) of the Zomato restaurant dataset using Python, Pandas, NumPy, Matplotlib, and Seaborn. The project focuses on data cleaning, visualization, and extracting business insights such as rating patterns, cost vs rating relationship, popular cuisines, and the impact of online delivery on restaurant performance.
# Zomato Restaurant Data Analysis 🍽️

## Project Overview
This project performs Exploratory Data Analysis (EDA) on a restaurant dataset to discover insights about restaurant ratings, pricing, cuisines, and customer preferences.

The goal of this project is to understand the key factors that influence restaurant success and provide data-driven business recommendations for restaurant owners.

---

## Problem Statement
The restaurant industry is highly competitive. Understanding customer behavior and market trends is essential for restaurant success.

This project analyzes restaurant data to answer important business questions such as:

- Which locations have the highest number of restaurants?
- Does online delivery affect restaurant ratings?
- What pricing strategies attract more customers?
- Which cuisines are most popular?
- Is there a relationship between restaurant cost and ratings?

## Dataset Information
The dataset contains information about restaurants including:

- Restaurant Name
- Location
- Online Order Availability
- Table Booking Availability
- Rating
- Number of Votes
- Approximate Cost for Two People
- Restaurant Type
- Cuisines Offered

Dataset Source: Kaggle – Zomato Bangalore Restaurants Dataset

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn

These tools were used for data cleaning, transformation, analysis, and visualization.

## Project Workflow

### 1. Dataset Understanding
Initial exploration of the dataset including:
- Total number of restaurants
- Number of cities covered
- Identification of numerical and categorical columns

### 2. Data Cleaning
Data preprocessing steps performed:
- Handling missing values
- Removing duplicate records
- Cleaning rating column values
- Converting cost column into numeric format
- Standardizing phone number format
- Renaming columns for better readability

### 3. Feature Engineering
New features were created to improve analysis.

Cost Category:
- Budget
- Mid Range
- Premium
- Luxury

Rating Category:
- Poor
- Average
- Good
- Excellent

### 4. Exploratory Data Analysis (EDA)

The analysis focuses on answering key business questions:

- Distribution of restaurants across cities
- Impact of online delivery on ratings
- Cost vs rating relationship
- Most popular cuisines
- Distribution of restaurant ratings
- Customer engagement through votes

Various visualizations were created using Matplotlib and Seaborn to understand patterns in the data.


## Key Insights

- Most restaurants fall within the mid-range pricing category.
- Restaurants offering online delivery services tend to receive slightly higher ratings.
- Certain locations have a very high concentration of restaurants, indicating strong competition.
- Popular cuisines dominate the restaurant market and attract more customers.
- Restaurants with higher customer engagement (votes) often maintain better ratings.

## Business Recommendations

Enable Online Delivery  
Restaurants should offer online delivery services to increase customer reach and improve engagement.

Adopt Mid-Range Pricing Strategy  
Mid-range restaurants tend to attract a larger customer base compared to very expensive restaurants.

Focus on Popular Cuisines  
Offering popular cuisines can significantly increase customer traffic.

Avoid Highly Saturated Locations  
New restaurants should consider opening in areas with lower restaurant density to reduce competition.

Encourage Customer Reviews  
Customer reviews and ratings help improve restaurant credibility and visibility.
## Project Structure

zomato-restaurant-data-analysis

data  
- zomato.csv  
- zomato_clean_dataset.csv  

notebooks  
- zomato_eda.ipynb  

images  
- rating_distribution.png  
- cost_vs_rating.png  
- cuisine_analysis.png  
requirements.txt  
README.md

## Future Improvements
Future improvements for this project include:

- Building a machine learning model to predict restaurant ratings
- Performing sentiment analysis on customer reviews
- Creating an interactive dashboard using Power BI or Tableau

## Author
Saketh Reddy
B.Tech Student | Aspiring AI/ML Engineer  
Interested in Data Analysis, Machine Learning, and solving real-world problems using data.

---

If you found this project useful, please consider giving it a star on GitHub.
