# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create images folder if not exists
os.makedirs("images", exist_ok=True)

# Load Dataset
df = sns.load_dataset('titanic')

# Save dataset locally
df.to_csv("data/titanic.csv", index=False)

# Display Basic Information
print("First 5 Rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Handle Missing Values
df['age'].fillna(df['age'].median(), inplace=True)
df['embarked'].fillna(df['embarked'].mode()[0], inplace=True)

# Drop deck column
df.drop(columns=['deck'], inplace=True)

# Check Again
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# -----------------------------
# Visualization 1: Survival Count
# -----------------------------
plt.figure(figsize=(6, 4))
sns.countplot(x='survived', data=df)
plt.title('Survival Count')
plt.savefig('images/survival_count.png')
plt.close()

# -----------------------------
# Visualization 2: Age Distribution
# -----------------------------
plt.figure(figsize=(8, 5))
sns.histplot(df['age'], bins=30, kde=True)
plt.title('Age Distribution')
plt.savefig('images/age_distribution.png')
plt.close()

# -----------------------------
# Visualization 3: Fare Distribution
# -----------------------------
plt.figure(figsize=(8, 5))
sns.histplot(df['fare'], bins=30, kde=True)
plt.title('Fare Distribution')
plt.savefig('images/fare_distribution.png')
plt.close()

# -----------------------------
# Visualization 4: Correlation Heatmap
# -----------------------------
plt.figure(figsize=(10, 6))

numeric_df = df.select_dtypes(include=np.number)

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap='coolwarm'
)

plt.title('Correlation Heatmap')
plt.savefig('images/heatmap.png')
plt.close()

# -----------------------------
# Visualization 5: Survival by Gender
# -----------------------------
plt.figure(figsize=(6, 4))
sns.countplot(x='sex', hue='survived', data=df)
plt.title('Survival by Gender')
plt.savefig('images/survival_by_gender.png')
plt.close()

# -----------------------------
# Visualization 6: Survival by Class
# -----------------------------
plt.figure(figsize=(6, 4))
sns.countplot(x='pclass', hue='survived', data=df)
plt.title('Survival by Passenger Class')
plt.savefig('images/survival_by_class.png')
plt.close()

print("\nEDA Completed Successfully")
print("All graphs saved inside images folder.") 