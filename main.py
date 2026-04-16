import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("meals.csv")

print("Preview of your data:")
print(df.head())

# -----------------------------
# 1. Daily total calories
# -----------------------------
daily_calories = df.groupby("Day")["Calories"].sum()

print("\nDaily Total Calories:")
print(daily_calories)

plt.figure(figsize=(8, 4))
plt.plot(daily_calories.index, daily_calories.values, marker='o', color='green')
plt.title("Daily Calorie Intake")
plt.xlabel("Day")
plt.ylabel("Calories")
plt.grid(True)
plt.tight_layout()
plt.show()

# -----------------------------
# 2. Nutrient Distribution (Pie Chart)
# -----------------------------
total_protein = df["Protein"].sum()
total_carbs = df["Carbs"].sum()
total_fat = df["Fat"].sum()

nutrients = [total_protein, total_carbs, total_fat]
labels = ["Protein", "Carbs", "Fat"]

plt.figure(figsize=(6, 6))
plt.pie(nutrients, labels=labels, autopct="%1.1f%%", startangle=90)
plt.title("Nutrient Distribution for the Week")
plt.tight_layout()
plt.show()

# -----------------------------
# 3. NumPy Statistics
# -----------------------------
cal_arr = df["Calories"].to_numpy()

print("\nNumPy Weekly Statistics:")
print("Average Calories:", np.mean(cal_arr))
print("Maximum Calories in one meal:", np.max(cal_arr))
print("Minimum Calories in one meal:", np.min(cal_arr))

plt.figure(figsize=(7, 4))
plt.hist(cal_arr, bins=5, color='orange', edgecolor='black')
plt.title("Calorie Distribution per Meal")
plt.xlabel("Calories")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# -----------------------------
# 4. Average calories per meal type
# -----------------------------
avg_meal = df.groupby("Meal")["Calories"].mean()

plt.figure(figsize=(8, 4))
plt.bar(avg_meal.index, avg_meal.values, color='skyblue')
plt.title("Average Calories per Meal Type")
plt.xlabel("Meal")
plt.ylabel("Average Calories")
plt.tight_layout()
plt.show()

print("\nProject completed successfully on Python 3.12!")
