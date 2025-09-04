import pyperclip as pc
import random
import string

# Function to randomly generate a password based on length
def generate_password(pass_length, use_numbers, use_symbols):

    letters = string.ascii_letters
    numbers = string.digits
    symbols = string.punctuation

    password = ""
    
    # Loop until generated password is equal to length
    while len(password) != pass_length:

        if use_numbers == "n" and use_symbols == "n":
            password += random.choice(letters)
        elif use_numbers == "y" and use_symbols == "n":
            password += random.choice(letters + numbers)
        elif use_numbers == "n" and use_symbols =="y":
            password += random.choice(letters + symbols)
        else:
            password += random.choice(letters + numbers + symbols)
            
    print("Generated password: " + password)

    # Add password to clipboard
    pc.copy(password)

# Main function with loop to get user input and generate password
def main():

    use_numbers = ""
    use_symbols = ""
    
    while True:
        try:
            pass_length = int(input("Enter password length: "))
        except ValueError:
            print("Please enter a number")

        # Loop until correct input for use numbers
        while use_numbers != "y" and use_numbers != "n":
            use_numbers = input("Include numbers? [y/n]: ").lower()

        # Loop until correct input for use symbols
        while use_symbols != "y" and use_symbols != "n":
            use_symbols = input("Include symbols? [y/n]: ").lower()

        generate_password(pass_length, use_numbers, use_symbols)

        retry = input("Create another password? [y/n]: ").lower()
        if retry != "y":
            print("Closing password generator...")
            break

if __name__ == "__main__":
    main()