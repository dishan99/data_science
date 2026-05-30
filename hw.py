# import pandas as pd

# #Reads the file salaries.csv
# df = pd.read_csv("salaries.csv")

# #Displays the first 5 rows of the dataset
# print(df.head())

# #Displays all the column names in the dataset
# print(df.columns)

# #Finds the maximum value from each column
# print("Highest value in the dataset: ", df.max())

# #Selects the TotalPay column and stores it in a variable called total
# total = df["TotalPay"]

# #FInds the highest salary in the TotalPay column
# print("Highesty total : ",total.max())

# #Finds the minimum salary in the TotalPay column
# print("Lowest total : ",total.min())

# #Calculates the standard variation of the salaries
# print("Standard deviation : ",total.std())

import pandas as pd
sal = pd.read_csv('salaries.csv')
sal.head().to_csv('head.csv')
sal.describe().to_csv('describe.csv')

# print(sal['BasePay'].iloc[148651])
# sal['BasePay'] = sal['BasePay'].fillna(sal['BasePay'].mean())
# print(sal['BasePay'].iloc[148651])
# print(sal['BasePay'].isnull().sum())

# print(sal['EmployeeName'])
# print(sal.iloc[sal['EmployeeName'] == 'SANAM MARIKHU'])

mean_total_pay = sal['TotalPay'].mean() 
print(mean_total_pay)

unique_job_titles = sal['JobTitle'].nunique()
print(unique_job_titles)

std_other_pay = sal['OtherPay'].std()
print(std_other_pay)

total_transit = sal[sal['JobTitle'] == 'TRANSIT OPERATOR'].shape[0]
print(total_transit)