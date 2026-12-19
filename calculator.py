def calculate(num1, op, num2):
  """Perform arithmetic operations with validation."""
  if op == "+":
    return num1 + num2
  elif op == "-":
    return num1 - num2
  elif op == "*":
    return num1 * num2
  elif op == "/":
    if num2 == 0:
      return "Error: Division by zero is not allowed."
    return num1 / num2
  else:
    return (
        f"Error: Invalid operator '{op}'. Please use only '+', '-', '*', or"
        " '/'."
    )


def main():
  print("=== Simple Python CLI Calculator ===")

  while True:
    try:
      num1 = float(input("\nEnter first number: "))
      op = input("Enter operator (+, -, *, /): ").strip()
      num2 = float(input("Enter second number: "))
    except ValueError:
      print("Error: Invalid input. Please enter valid numeric values.")
      continue

    result = calculate(num1, op, num2)
    print(f"Result: {result}")

    choice = input("\nDo you want to perform another calculation? (y/n): ").strip().lower()
    if choice not in ("y", "yes"):
      print("Goodbye!")
      break


if __name__ == "__main__":
  main()