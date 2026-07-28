from pkg.calculator import Calculator

def test():
    calculator = Calculator()
    
    # Case 1: The reported buggy case
    expr1 = "3 + 7 * 2"
    res1 = calculator.evaluate(expr1)
    print(f"'{expr1}' = {res1} (Expected: 17.0)")
    
    # Case 2: Check if it's actually giving 20
    if res1 == 20.0:
        print("BUG FOUND: 3 + 7 * 2 resulted in 20.0")
    else:
        print("SUCCESS: 3 + 7 * 2 resulted in 17.0")

if __name__ == "__main__":
    test()
