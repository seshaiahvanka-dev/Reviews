from faker import Faker
import pandas as pd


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

df.to_csv("fake_data.csv", index=False)

df_loaded = pd.read_csv("fake_data.csv")

print("Head:\n", df_loaded.head(), "\n")
print("Tail:\n", df_loaded.tail(), "\n")
print("Info:\n")
print(df_loaded.info())
print("\nDescribe:\n", df_loaded.describe(), "\n")

names_series = df_loaded["Name"]
salary_df = df_loaded[["Name", "Salary"]]

print("Names Series:\n", names_series, "\n")
print("Salary DataFrame:\n", salary_df, "\n")

print("Data Types:\n", df_loaded.dtypes)























