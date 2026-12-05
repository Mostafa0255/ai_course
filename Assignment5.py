#Task 1
def sum_digits(num):
    """""This Function Calculates The Sum Of Digits in a Number"""
    sum=0
    for i in str(num):
        sum+=num%10
        num=num//10

    return sum

print(sum_digits(1234))
print(sum_digits(507))
print(sum_digits(5))
print(sum_digits(0))

print("******************************************************************")
#Task 2 
arr = [2, 5, 8, 12, 16, 23, 38]
def binary_search(arr,target):
    left=0
    right=len(arr)-1
    while left<=right:
        mid=(left+right)//2

        if arr[mid]==target:
            return mid
        elif arr[mid]<target:
            left=mid+1
        else:
            right=mid-1
    return -1


print(binary_search(arr, 16))
print(binary_search(arr, 2))
print(binary_search(arr, 38))
print(binary_search(arr, 10))
print(binary_search([], 5))
print(binary_search([7], 7))