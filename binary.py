decimal_num=int(input("Enter a decimal number : "))
binary_num = bin(decimal_num).replace("0b", "")
print(binary_num, decimal_num)