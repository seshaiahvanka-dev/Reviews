import numpy as np
from faker import Faker


fake = Faker()

ages = np.array([fake.random_int(min=18, max=60) for i in range(10)])
print("1D Array Ages:\n", ages)

salaries = np.array([[fake.random_int(min=30000, max=100000) for i in range(3)] for i in range(5)])
print("2D Array Salaries:\n", salaries)

print("\nSlicing Ages OF first 5:", ages[:5])

reshaped = ages.reshape(2, 5)
print("\nReshaped Ages 2 rows 5 col:\n", reshaped)

print("\nMathematical Operations:")
print("Ages + 5:\n", ages + 5)
print("Salaries in 10 percent hike:\n", salaries * 1.1)
print("Mean of Ages:", np.mean(ages))
print("Max Salary:", np.max(salaries))







