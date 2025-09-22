number = int(input("Enter a number:"))
choice = input("Would you want it Doubled or Tripled?")

if choice == "double":
    result = number * 2
elif choice == "triple":
    result = number * 3

else:
    print("Invalid Option")

print("Result=", result)


