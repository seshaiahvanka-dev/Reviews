from faker import Faker
import pandas as pd
import numpy as np


fake = Faker()

data = []
for i in range(10): 
    data.append({
        "Name": fake.name(),
        "Email": fake.email(),
        "Address": fake.address(),
        "DOB": fake.date_of_birth(minimum_age=18, maximum_age=60),
        "Salary": fake.random_int(min=30000, max=120000)
    })

df = pd.DataFrame(data)

print('\nThe mean of the Salaries:')
print(df['Salary'].mean())

print('\nThe median of the Salaries:')
print(df['Salary'].median())

print('\nThe Standard Deviation of the Salaries:')
print(df['Salary'].std())

print('\nThe Description of the dataframe:')
print(df['Salary'].describe())