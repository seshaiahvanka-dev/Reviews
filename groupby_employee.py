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

age_salary = df.groupby('Name')['Salary'].agg(['mean', 'max', 'min', 'count'])
print(age_salary)