import numpy as np
#creating array using user input
n=int(input("Enter number of elements:"))
elements=[]
for i in range(n):
    value=int(input(f"Enter elment{i+1}:"))
    elements.append(value)
arr=np.array(elements)
print("\n Original Array:",arr)
#slicing
print("Sliced Array (index 1 to 3):",arr[1:4])
#Integer Array Indexing
indices=[0,2]
print("Integer Indexing (0,2):",arr[indices])
#Boolean Indexing
print("Elements greater than 5:",arr[arr>5])
#Basic Operations
print("Array+2:",arr+2)
print("Array*2:",arr*2)
print("Array Mean:",np.mean(arr))
print("Array Sum:",np.sum(arr))
