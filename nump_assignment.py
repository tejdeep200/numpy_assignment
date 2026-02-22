#task 1
import numpy as np

# Task 1: Creating NumPy Arrays
array_1d = np.arange(1, 11)
array_2d = np.arange(1, 10).reshape(3, 3)
array_from_list = np.array([10, 20, 30, 40, 50])

print("Shape of array_1d:", array_1d.shape)
print("Data type of array_1d:", array_1d.dtype)

print("Shape of array_2d:", array_2d.shape)
print("Data type of array_2d:", array_2d.dtype)

print("Shape of array_from_list:", array_from_list.shape)
print("Data type of array_from_list:", array_from_list.dtype)

#task 2
# Task 2: Important Mathematical Operations
A = np.array([10, 20, 30, 40])
B = np.array([1, 2, 3, 4])

addition = A + B
print("\nAddition (A + B):", addition)

subtraction = A - B
print("Subtraction (A - B):", subtraction)

multiplication = A * B
print("Multiplication (A * B):", multiplication)

division = A / B
print("Division (A / B):", division)

power = A ** 2
#extra task
import numpy as np

A = np.array([10, 20, 30, 40])
B = np.array([1, 2, 3, 4])

addition = np.add(A, B)
print("\nAddition using np.add():", addition)

subtraction = np.subtract(A, B)
print("Subtraction using np.subtract():", subtraction)

multiplication = np.multiply(A, B)  # Using np.multiply instead of *
print("Multiplication using np.multiply():", multiplication)

division = np.divide(A, B)  # Using np.divide instead of /
print("Division using np.divide():", division)

power = np.power(A, 2)  # Using np.power instead of A**2
print("Power using np.power():", power)

#task 3
values = np.array([2, 4, 6, 8, 10])

# 1. Square root of each element
sqrt_values = np.sqrt(values)
print("\nSquare root of each element:", sqrt_values)

# 2. Exponential of each element
exp_values = np.exp(values)
print("Exponential of each element:", exp_values)

# 3. Natural logarithm of each element
log_values = np.log(values)
print("Natural logarithm of each element:", log_values)

# 4. Sum of all elements
sum_values = np.sum(values)
print("Sum of all elements:", sum_values)

# 5. Cumulative sum of elements
cumsum_values = np.cumsum(values)
print("Cumulative sum of elements:", cumsum_values)

#task 4
data = np.array([[10, 20, 30],
                 [40, 50, 60],
                 [70, 80, 90]])

# 1. Row-wise sum
row_sum = np.sum(data, axis=1)
print("\nRow-wise sum:", row_sum)

# 2. Column-wise sum
col_sum = np.sum(data, axis=0)
print("Column-wise sum:", col_sum)

# 3. Minimum value
min_value = np.min(data)
print("Minimum value:", min_value)

# 4. Maximum value
max_value = np.max(data)
print("Maximum value:", max_value)

# 5. Overall mean
mean_value = np.mean(data)
print("Overall mean:", mean_value)

# Task 5: Statistical Operations
marks = np.array([78, 85, 90, 66, 72, 88, 95, 60])

mean_marks = np.mean(marks)
print("\nMean:", mean_marks)

median_marks = np.median(marks)
print("Median:", median_marks)

variance_marks = np.var(marks)
print("Variance:", variance_marks)

std_dev_marks = np.std(marks)
print("Standard Deviation:", std_dev_marks)

min_marks = np.min(marks)
max_marks = np.max(marks)
print("Minimum:", min_marks)
print("Maximum:", max_marks)

range_marks = max_marks - min_marks
print("Range (max - min):", range_marks)

#task 6
import numpy as np

marks = np.array([78, 85, 90, 66, 72, 88, 95, 60])

# 1. Sort the array
sorted_marks = np.sort(marks)
print("\nSorted Marks:", sorted_marks)

# 2. Find percentiles
percentile_25 = np.percentile(marks, 25)
percentile_50 = np.percentile(marks, 50)
percentile_75 = np.percentile(marks, 75)

print("\n25th Percentile:", percentile_25)
print("50th Percentile (Median):", percentile_50)
print("75th Percentile:", percentile_75)

# 3. Count how many students scored above average
average_marks = np.mean(marks)
above_average_count = np.sum(marks > average_marks)
print("\nNumber of students who scored above average:", above_average_count)

#task 7
sales = np.array([1200, 1500, 900, 2000, 1800, 1700, 1600])

# 1. Total weekly sales
total_sales = np.sum(sales)
print("\nTotal Weekly Sales:", total_sales)

# 2. Average daily sales
average_sales = np.mean(sales)
print("Average Daily Sales:", average_sales)

# 3. Highest and lowest sales day
highest_sales = np.max(sales)
lowest_sales = np.min(sales)
print("\nHighest Sales Day:", highest_sales)
print("Lowest Sales Day:", lowest_sales)

# 4. Standard deviation of sales
std_dev_sales = np.std(sales)
print("\nStandard Deviation of Sales:", std_dev_sales)

# 5. Identify days where sales were above average
days_above_average = sales[sales > average_sales]
print("\nSales above average:", days_above_average)