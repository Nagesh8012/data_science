#program to demonstrate tuple operations
elements=[]
n=int(input("Enter number of elements:"))
for i in range(n):
    value=input(f"Enter element{i+1}:")
    elements.append(value)
t=tuple(elements)
print("\n Tuple:",t)
print("Length of tuple:",len(t))
index=int(input("Element index to access element:"))
print("Element at index",index,"is:",t[index])
