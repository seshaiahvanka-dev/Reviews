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

print('The filtered data based on our requirement:\n')
filter_array = np.array([True,False,True,False,True,False,True,False,True,False])
x = df['Salary']
print(x[filter_array])

print("\nThe data is Sorted by using the Salary:\n")
print(df.sort_values(by='Salary'))

print('\nThe Salary Increased By 5k:\n')
print(df["Salary"]+5000)