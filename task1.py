import pandas as pd
from collections import Counter

# Load dataset
df = pd.read_csv("Dataset .csv")

# Split cuisines
cuisines = df['Cuisines'].dropna().str.split(', ')

# Create empty list
all_cuisines = []

# Add cuisines to list
for cuisine_list in cuisines:
    all_cuisines.extend(cuisine_list)

# Count cuisines
cuisine_count = Counter(all_cuisines)

# Find top 3 cuisines
top_3 = cuisine_count.most_common(3)

# Print top cuisines
print("Top 3 Cuisines:")
print(top_3)

# Total number of restaurants
total_restaurants = len(df)

# Calculate percentage
print("\nPercentage of Restaurants:")

for cuisine, count in top_3:
    percentage = (count / total_restaurants) * 100
    print(f"{cuisine}: {percentage:.2f}%")