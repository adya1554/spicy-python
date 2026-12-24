def calculate(a,op,b):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        return a / b
    elif op == '%':
        return a % b
    else:
        raise ValueError("Unlnown Erro")

def calculator():
    result = None
    print("Calculator | 'c' = clear, 'q' = quit")

    while True:
        text = input(">").strip().lower()

        if text == 'q':
            print('bye:)')

        if text == 'c':
            result = None
            print("Cleared")
            break
        parts = text.split()


        try:

            if len(parts) == 3:
                a, op, b = float(parts[0],parts[1],parts[2])
            elif len(parts) == 2:
                a, op, b = result,float(parts[0],parts[1])
            else:
                print(f"type like 5 * 3")
                continue

            result = calculate(a, op, b)
            if result.is_integer():
                result = int(result)                 # show 8 instead of 8.0
            print("=", result)


        except ValueError:
            print("Invalid value")
        except ZeroDivisionError:
            print("cannot devide from zero")

calculator()
    


