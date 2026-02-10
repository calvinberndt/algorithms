import time

list_of_numbers = []
for i in range(100000):
    list_of_numbers.append(i)
    
# Sequential Search
def sequential_search(list_of_numbers, search_number):
    '''
    Sequential search is a simple search algorithm that iterates through a list of numbers and checks if the current number is equal to the search number.
    If it is, it returns the index of the number. If it is not, it continues to the next number.
    If the search number is not found, it returns -1.
    '''
    for i in range(len(list_of_numbers)):
        if list_of_numbers[i] == search_number:
            return i
    return -1

def binary_search(list_of_numbers, search_number):
    '''
    Binary search is a search algorithm that divides the list into two halves and checks if the search number is in the left or right half.
    If it is, it returns the index of the number. If it is not, it continues to the next number.
    If the search number is not found, it returns -1.
    '''
    left = 0
    right = len(list_of_numbers) - 1
    while left <= right:
        mid = (left + right) // 2
        if list_of_numbers[mid] == search_number:
            return mid
        elif list_of_numbers[mid] < search_number:
            left = mid + 1
        else:
            right = mid - 1
        return -1


def binary_search_recursive(list_of_numbers, search_number, left, right):
    '''
    Binary search recursive is a search algorithm that divides the list into two halves and checks if the search number is in the left or right half.
    If it is, it returns the index of the number. If it is not, it continues to the next number.
    If the search number is not found, it returns -1.
    '''
    if left > right:
        return -1 
    mid = (left + right) // 2
    if list_of_numbers[mid] == search_number:
        return mid
    elif list_of_numbers[mid] < search_number:
        return binary_search_recursive(list_of_numbers, search_number, mid + 1, right)
    else:
        return binary_search_recursive(list_of_numbers, search_number, left, mid - 1)
    return -1

def run_time():
    start_time = time.time()
    sequential_search(list_of_numbers, 4997)
    end_time = time.time()
    print(f"Sequential search time: {end_time - start_time} seconds")
    start_time = time.time()
    binary_search(list_of_numbers, 4997)
    end_time = time.time()
    print(f"Binary search time: {end_time - start_time} seconds")
    start_time = time.time()
    binary_search_recursive(list_of_numbers, 4997, 0, len(list_of_numbers) - 1)
    end_time = time.time()
    print(f"Binary search recursive time: {end_time - start_time} seconds")

run_time()