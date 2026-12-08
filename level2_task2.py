import pandas as pd

# Load dataset
df = pd.read_csv("Dataset .csv")

# -----------------------------------
# Most Common Cuisine Combinations
# -----------------------------------

# Count cuisine combinations
cuisine_combinations = df['Cuisines'].value_counts()

# Top 10 combinations
top_combinations = cuisine_combinations.head(10)

print("Top 10 Most Common Cuisine Combinations:\n")
print(top_combinations)

# -----------------------------------
# Average Ratings of Cuisine Combinations
# -----------------------------------

# Group by cuisines and calculate average ratings
average_ratings = df.groupby('Cuisines')['Aggregate rating'].mean()

# Top rated cuisine combinations
top_rated = average_ratings.sort_values(ascending=False).head(10)

print("\nTop 10 Highest Rated Cuisine Combinations:\n")
print(top_rated.round(2))