import pandas as pd

# Load dataset
df = pd.read_csv("Dataset .csv")

# -------------------------------
# 1. City with highest restaurants
# -------------------------------

# Count restaurants in each city
city_counts = df['City'].value_counts()

# Find city with highest number of restaurants
top_city = city_counts.idxmax()
top_count = city_counts.max()

print("City with highest number of restaurants:")
print(top_city, "-", top_count)

# -------------------------------
# 2. Average rating for each city
# -------------------------------

# Calculate average ratings
average_ratings = df.groupby('City')['Aggregate rating'].mean()

print("\nAverage Rating for Each City:")
print(average_ratings.round(2))

# -------------------------------
# 3. City with highest average rating
# -------------------------------

# Find city with highest average rating
highest_rating_city = average_ratings.idxmax()
highest_rating = average_ratings.max()

print("\nCity with Highest Average Rating:")
print(highest_rating_city, "-", round(highest_rating, 2))