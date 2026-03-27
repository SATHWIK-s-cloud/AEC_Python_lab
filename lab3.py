import pandas as pd

# Load covid dataset
covid = pd.read_csv("covid_data.csv")

print("COVID DATASET")
print("\nFirst 5 records")
print(covid.head())

print("\nLast 5 records")
print(covid.tail())

print("\nDataset Structure")
print(covid.info())

print("\nStatistical Summary")
print(covid.describe())

# Recovery rate calculation
covid["Recovery_Rate"] = covid["Recovered"] / covid["Cases"]

print("\nDataset with Recovery Rate")
print(covid)


# Load employee dataset
employee = pd.read_csv("employee_data.csv")

print("\nEmployee Dataset")
print("\nFirst 5 records")
print(employee.head())

print("\nDataset Structure")
print(employee.info())

print("\nStatistics for Age and Salary")
print(employee[["Age", "Salary"]].describe())