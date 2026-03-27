import pandas as pd

# Load COVID dataset
covid = pd.read_csv("covid_data.csv")

print("COVID Dataset")
print("\nFirst 5 records")
print(covid.head())

print("\nLast 5 records")
print(covid.tail())

print("\nDataset Structure")
print(covid.info())

# Statistical summary
print("\nStatistical Summary")
print(covid.describe())

# Recovery Rate calculation
covid["Recovery_Rate"] = covid["Recovered"] / covid["Confirmed"]

print("\nDataset with Recovery Rate")
print(covid)


# -------------------------------
# Employee Dataset
# -------------------------------
employee = pd.read_csv("employee_data.csv")

print("\nEmployee Dataset")
print("\nFirst 5 records")
print(employee.head())

print("\nDataset Structure")
employee.info()

print("\nStatistics for Age and Salary")
print(employee[["Age", "Salary"]].describe())