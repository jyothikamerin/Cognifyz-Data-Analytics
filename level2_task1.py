import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Dataset .csv")

# -----------------------------------
# Distribution of Aggregate Ratings
# -----------------------------------

# Create histogram
plt.hist(df['Aggregate rating'], bins=10)

# Add title and labels
plt.title("Distribution of Aggregate Ratings")
plt.xlabel("Aggregate Rating")
plt.ylabel("Number of Restaurants")

# Show histogram
plt.show()

# -----------------------------------
# Most Common Rating Range
# -----------------------------------

rating_ranges = pd.cut(
    df['Aggregate rating'],
    bins=[0, 1, 2, 3, 4, 5]
)

most_common_range = rating_ranges.value_counts().idxmax()

print("Most Common Rating Range:")
print(most_common_range)

# -----------------------------------
# Average Number of Votes
# -----------------------------------

average_votes = df['Votes'].mean()

print("\nAverage Number of Votes:")
print(round(average_votes, 2))