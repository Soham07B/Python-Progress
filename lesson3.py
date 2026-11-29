numbers = [10, 20, 30, 40]

def calculate_average(numbers):
    total=0
    for number in numbers:   #return sum(numbers) / len(numbers) [Also a way]
        total+=number
    return total/len(numbers)
    
result = calculate_average(numbers)

print(result)


def calculate_average(numbers):
    return sum(numbers) / len(numbers)

def divide_numbers(a, b):
    try:
        result = a / b
        return result

    except ZeroDivisionError:
        print("Cannot divide by zero")


print(divide_numbers(10, 2))
print(divide_numbers(10, 0))
