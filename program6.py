import numpy as np
import statistics
#Read number of elements
n=int(input("Enter number of elements:"))
data=[]
for i in range(n):
    value = float(input(f"Enter element{i+1}:"))
    data.append(value)
arr=np.array(data)
print("\nData:",arr)
#Summary statistics
mean = np.mean(arr)
median=np.median(arr)
mode=statistics.mode(arr)
variance=np.var(arr)
std_dev=np.std(arr)
print("\n Summary Statistics:")
print("Mean:",mean)
print("Median:",median)
print("Mode:",mode)
print("Varience:",variance)
print("Standard Deviation:",std_dev)