import pandas as pd
import folium

# Load dataset
df = pd.read_csv("Dataset .csv")

# Create a map centered around average coordinates
restaurant_map = folium.Map(
    location=[df['Latitude'].mean(), df['Longitude'].mean()],
    zoom_start=5
)

# Add restaurant locations to map
for index, row in df.iterrows():
    folium.CircleMarker(
        location=[row['Latitude'], row['Longitude']],
        radius=2,
        popup=row['Restaurant Name'],
        color='blue',
        fill=True,
        fill_color='blue'
    ).add_to(restaurant_map)

# Save map as HTML file
restaurant_map.save("restaurant_map.html")

print("Map has been created successfully!")
print("Open restaurant_map.html to view the map.")