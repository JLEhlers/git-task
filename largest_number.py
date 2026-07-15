# Use a recursive function to find the largest number in a list of numbers
def largest_number(numbers):

    if len(numbers) == 1:
        return numbers[0]
    
    # Compare the first number with the largest number in the rest of the list
    else:
        max_of_rest = largest_number(numbers[1:])
        if numbers[0] > max_of_rest:
            return numbers[0]
        else:
            return max_of_rest
        
# Call the function with a list of numbers and print the result.
numbers = [1, 2, 3, 4, 5]
print(largest_number(numbers))