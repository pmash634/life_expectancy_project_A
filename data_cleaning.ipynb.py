# life expectancy project 
# Author purity wanjiku macharia
# Importing Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns 
# Loading and Inspecting data 
df = pd.read_csv("Life Expectancy Data.csv")
df.head()
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
df.describe()
df.info()
print(df.isnull().sum().sort_values(ascending=False))
# Cleaning missing values
df['life_expectancy'] = df['life_expectancy'].fillna(df['life_expectancy'].mean())
df['hepatitis_b'] = df['hepatitis_b'].fillna(df['hepatitis_b'].median())
df['bmi'] = df['bmi'].fillna(df['bmi'].mean())
df['gdp'] = df['gdp'].fillna(df['gdp'].mean())
df['population'] = df['population'].fillna(df['population'].median())
df['income_composition_of_resources'] = df['income_composition_of_resources'].fillna(df['income_composition_of_resources'].mean())
df['schooling'] = df['schooling'].fillna(df['schooling'].median())
df['year'] = df['year'].astype(int)
df['status'] = df['status'].astype('category')
df.duplicated().sum()
df.drop_duplicates()
df['status'] = df['status'].str.strip().str.capitalize()
df = df[(df['life_expectancy'] > 30) & (df['life_expectancy'] < 100)]
print(df['year'].min(), df['year'].max())  
print(df[df['gdp'] < 0])  
# final summary                  
plt.figure(figsize=(10, 8))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.show()
plt.figure(figsize=(12,6))
sns.barplot(x='Country', y='Life expectancy ', data=df.head(10))
plt.xticks(rotation=45)
plt.title('Top 10 Countries (First 10 in dataset)')
plt.show()
df.groupby('Status')['Life expectancy '].mean()
df.to_csv("Cleaned_Life_Expectancy.csv", index=False)

