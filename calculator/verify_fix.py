from pkg.calculator import Calculator

calc = Calculator()

cases = [
    ("3 + 7 * 2", 17.0),
    ("2 + 3 * 4", 14.0),
    ("10 - 4 - 3", 3.0),
    ("20 / 2 * 3", 30.0),
]

for expr, expected in cases:
    got = calc.evaluate(expr)
    status = "OK" if got == expected else "FAIL"
    print(f"{expr} = {got} (expected {expected}) [{status}]")
