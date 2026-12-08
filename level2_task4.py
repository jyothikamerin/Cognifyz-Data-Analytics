import pandas as pd

# Load dataset
df = pd.read_csv("Dataset .csv")

# -----------------------------------
# Identify Restaurant Chains
# -----------------------------------

# Count restaurant names
restaurant_counts = df['Restaurant Name'].value_counts()

# Filter chains (restaurants appearing more than once)
chains = restaurant_counts[restaurant_counts > 1]

print("Top Restaurant Chains:\n")
print(chains.head(10))

# -----------------------------------
# Ratings and Popularity of Chains
# -----------------------------------

# Analyze average ratings and votes
chain_analysis = df.groupby('Restaurant Name').agg({
    'Aggregate rating': 'mean',
    'Votes': 'mean'
})

# Keep only restaurant chains
chain_analysis = chain_analysis.loc[chains.index]

# Sort by ratings
top_chains = chain_analysis.sort_values(
    by='Aggregate rating',
    ascending=False
)

print("\nTop Rated Restaurant Chains:\n")
print(top_chains.head(10).round(2))