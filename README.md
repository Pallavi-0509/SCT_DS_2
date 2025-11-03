# Titanic Dataset Analysis
This project explores the Titanic dataset to understand factors that influenced passenger survival.  
Using Python, the script performs data cleaning, transformation, and visualization to identify key survival patterns.

## Project Overview
The script:
1. Loads the Titanic dataset (`train.csv`).
2. Cleans the data by:
   - Filling missing `Age` values with the median.
   - Filling missing `Embarked` values with the mode.
   - Dropping the `Cabin` column if present.
   - Removing duplicate rows.
3. Converts `Sex`, `Pclass`, and `Survived` columns to categorical data types.
4. Visualizes:
   - Age distribution
   - Survival by gender
   - Age vs Fare (colored by survival)
   - Survival rate by passenger title (Mr, Mrs, Miss, etc.)

## Technologies Used
- Python 3.x  
- pandas  
- matplotlib  
- seaborn  

## Dataset
- Source: [Kaggle – Titanic: Machine Learning from Disaster](https://www.kaggle.com/c/titanic/data)  
- File used: `train.csv`  
- Update the file path in the code with your own local path  
