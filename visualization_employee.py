from faker import Faker
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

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

plt.figure(figsize=(10,5))
sns.barplot(x="Name", y="Salary", data=df)
plt.xticks(rotation=45)
plt.title("Bar Chart: Salary by Employee")
plt.show()

df_sorted = df.sort_values("DOB")
plt.figure(figsize=(10,5))
plt.plot(df_sorted["DOB"], df_sorted["Salary"], marker="o")
plt.xticks(rotation=45)
plt.title("Line Chart: Salary vs DOB")
plt.show()

plt.figure(figsize=(8,5))
plt.hist(df["Salary"], bins=5, color="skyblue", edgecolor="black")
plt.title("Histogram: Salary Distribution")
plt.show()

plt.figure(figsize=(8,8))
plt.pie(df["Salary"], labels=df["Name"], autopct="%1.1f%%")
plt.title("Pie Chart: Salary Share by Employee")
plt.show()

plt.figure(figsize=(8,5))
plt.scatter(df["DOB"], df["Salary"], color="green")
plt.xticks(rotation=45)
plt.title("Scatter Plot: DOB vs Salary")
plt.show()

plt.figure(figsize=(8,5))
sns.boxplot(y=df["Salary"])
plt.title("Box Plot: Salary Spread")
plt.show()

plt.figure(figsize=(6,4))
sns.heatmap(df[["Salary"]].corr(), annot=True, cmap="coolwarm")
plt.title("Heatmap: Salary Correlation")
plt.show()
