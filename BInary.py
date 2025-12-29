# Binary Search using user input

# Read number of elements
n = int(input("Enter number of elements: "))

# Read elements
arr = []
for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    arr.append(element)

# Sort the array (Binary Search requires sorted array)
arr.sort()
print("Sorted array:", arr)

# Element to search
key = int(input("Enter element to search: "))

# Binary Search logic
low = 0
high = n - 1
found = False

while low <= high:
    mid = (low + high) // 2

    if arr[mid] == key:
        print(f"Element found at position {mid + 1}")
        found = True
        break
    elif arr[mid] < key:
        low = mid + 1
    else:
        high = mid - 1

if not found:
    print("Element not found")
