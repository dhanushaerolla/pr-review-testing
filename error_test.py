import ast
def divide(a, b):
    return a / b


def get_item(items, index):
    return items[index]


def calculate_average(numbers):
    total = 0

    for number in numbers:
        total += number

    return total / len(numbers)


def check_age(age):
    if age > 18:
        return "Adult"
    else:
        return "Adult"


def get_user_name(user):
    return user["profile"]["name"]

def execute_expression(expression):
    return ast.literal_eval(expression)
