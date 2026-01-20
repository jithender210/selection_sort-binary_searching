
def selection_sort(ary):
    n=len(ary)
    for i in range(n-1):
        min_inx=i
        for j in range (i+1,n):
            if ary[j]<ary[min_inx]:
                min_inx=j
        ary[i],ary[min_inx]=ary[min_inx],ary[i]
def binary_search(ary, target):
    left=0
    right=len(ary)-1
    while left <=right:
        mid=(left +right)//2
        if ary[mid] ==target:
            return mid
        elif ary[mid] < target:
            left =mid +1
        elif ary[mid] > target:
            right =mid-1
    return -1
def is_sorted(ary):
    n=len(ary)
    for i in range(n-1):
        if ary[i]>ary[i+1]:
            return False
    return True
        
ary = []
n = int(input("Enter number of elements: "))
for i in range(n):
    value = int(input(f"Enter element {i+1}: "))
    ary.append(value)
target = int(input("Enter the element to search for: "))
if is_sorted(ary):
    result =binary_search(ary, target)
    if result != -1:
        print("Element is present at index:", str(result))
    else:
        print("Element is not present in array")
else:
    selection_sort(ary)
    print("Sorted array is:", ary)
    result =binary_search(ary, target)
    if result != -1:
        print("Element is present at index:", str(result))
    else:
        print("Element is not present in array")
    
 