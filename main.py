def binary_to_decimal(binary_str):
   
    if not binary_str or any(ch not in '01' for ch in binary_str):
        raise ValueError("Invalid binary number. Only '0' and '1' are allowed.")

    return int(binary_str, 2)


if __name__ == "__main__":
    binary_input = input("Enter a binary number: ").strip()
    
decimal_value = binary_to_decimal(binary_input)
print(f"Decimal equivalent of {binary_input} is {decimal_value}")
   