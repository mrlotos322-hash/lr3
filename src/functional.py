def calculate(num1: float, num2: float, operation: str):
    """Выполняет арифметические операции"""
    if operation == "сложение":
        return num1 + num2
    elif operation == "вычитание":
        return num1 - num2
    elif operation == "умножение":
        return num1 * num2
    elif operation == "деление":
        if num2 == 0:
            raise ValueError("Деление на ноль невозможно")
        return num1 / num2
    else:
        raise ValueError("Неизвестная операция")
