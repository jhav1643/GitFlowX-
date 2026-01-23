def add_number(a: int, b: int) -> int:
    """Returns the sum of two numbers."""
    return a + b

def multiply_number(a: int, b: int) -> int:
    """Returns the product of two numbers."""
    return a * b

def subtract_number(a: int, b: int) -> int:
    """Returns the difference of two numbers."""
    return a - b

def divide_number(a: int, b: int) -> float:
    """Returns the quotient of two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b    

def power_number(a: int, b: int) -> int:
    """Returns a raised to the power of b."""
    return a ** b

def modulus_number(a: int, b: int) -> int:
    """Returns the modulus of two numbers."""
    return a % b    

def floor_divide_number(a: int, b: int) -> int:
    """Returns the floor division of two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a // b

def max_number(a: int, b: int) -> int:
    """Returns the maximum of two numbers."""
    return max(a, b)

def min_number(a: int, b: int) -> int:
    """Returns the minimum of two numbers."""
    return min(a, b) 

def average_number(a: int, b: int) -> float:
    """Returns the average of two numbers."""
    return (a + b) / 2

def absolute_number(a: int) -> int: 
    """Returns the absolute value of a number."""
    return abs(a)   

if __name__ == "__main__":
    # Example usage
    print("Add:", add_number(5, 3))
    print("Multiply:", multiply_number(5, 3))
    print("Subtract:", subtract_number(5, 3))
    print("Divide:", divide_number(5, 3))
    print("Power:", power_number(5, 3))
    print("Modulus:", modulus_number(5, 3))
    print("Floor Divide:", floor_divide_number(5, 3))
    print("Max:", max_number(5, 3))
    print("Min:", min_number(5, 3))
    print("Average:", average_number(5, 3))
    print("Absolute:", absolute_number(-5)) 