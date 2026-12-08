import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Dataset .csv")

# Count restaurants in each price range
price_counts = df['Price range'].value_counts().sort_index()

# Create bar chart
plt.bar(price_counts.index, price_counts.values)

# Add title and labels
plt.title("Price Range Distribution")
plt.xlabel("Price Range")
plt.ylabel("Number of Restaurants")

# Show chart
plt.show()

# Calculate percentage
percentage = (price_counts / len(df)) * 100

print("Percentage of Restaurants in Each Price Range:")

for price, percent in percentage.items():
    print(f"Price Range {price} → {percent:.2f}%")