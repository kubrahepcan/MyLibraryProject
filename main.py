import random
import string

while True:
    length = int(input("Please enter your length of the password (-1 to exit): "))

    if length == -1:
        print("Exiting...")
        break

    random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=length))
    print("Generated password:", random_string)
