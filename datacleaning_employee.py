import numpy as np
import pandas as pd
from faker import Faker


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

print("The data in the Dataframe:\n")
print(df.to_string())

print("\nAll the missing Values\n")
print(df.isnull())

print("\nAll the duplicated Values\n")
print(df.duplicated())