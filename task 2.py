import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv(r"E:\Not college\IIIIII\train.csv")

df['Age'] = df['Age'].fillna(df['Age'].median())
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])
if 'Cabin' in df.columns:
    df.drop('Cabin', axis=1, inplace=True)
df.drop_duplicates(inplace=True)
df['Sex'] = df['Sex'].astype('category')
df['Pclass'] = df['Pclass'].astype('category')
df['Survived'] = df['Survived'].astype('category')
sns.histplot(df['Age'], bins=20, kde=True)
plt.title('Age Distribution')
plt.show()
sns.countplot(x='Sex', hue='Survived', data=df)
plt.title('Survival by Gender')
plt.show()
sns.scatterplot(x='Age', y='Fare', hue='Survived', data=df)
plt.title('Age vs Fare (Colored by Survival)')
plt.show()
df['Survived'] = pd.to_numeric(df['Survived'], errors='coerce')
df['Title'] = df['Name'].str.extract(r' ([A-Za-z]+)\.', expand=False)
df['Title'] = df['Title'].replace(['Mlle', 'Ms'], 'Miss')
df['Title'] = df['Title'].replace(['Mme'], 'Mrs')
df['Title'] = df['Title'].replace(
    ['Countess', 'Lady', 'Sir', 'Jonkheer', 'Don', 'Dona', 'Rev', 'Dr', 'Major', 'Col', 'Capt'],
    'Rare'
)
title_survival = df.groupby('Title')['Survived'].mean().reset_index()
title_survival['Survived'] = title_survival['Survived'] * 100 
plt.figure(figsize=(8,5))
sns.barplot(x='Title', y='Survived', hue='Title', data=title_survival, palette='coolwarm', legend=False)
plt.title('Survival Rate by Passenger Title')
plt.ylabel('Survival Rate (%)')
plt.xlabel('Title')
plt.show()
