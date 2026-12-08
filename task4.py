import pandas as pd

# Load dataset
df = pd.read_csv("Dataset .csv")

# Count restaurants offering online delivery
online_delivery_counts = df['Has Online delivery'].value_counts()

# Calculate percentage
percentage_online_delivery = (online_delivery_counts / len(df)) * 100

print("Percentage of Restaurants Offering Online Delivery:")

for delivery, percent in percentage_online_delivery.items():
    print(f"{delivery} → {percent:.2f}%")

# Calculate average ratings
average_ratings = df.groupby('Has Online delivery')['Aggregate rating'].mean()

print("\nAverage Ratings:")

for delivery, rating in average_ratings.items():
    print(f"{delivery} → {rating:.2f}")