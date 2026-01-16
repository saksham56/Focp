import random

# Ask user to enter a password
password = input("Enter your password: ")

# Check password length
if len(password) < 9:
    print("\nPassword too short.")
    exit()  # Exit program if password is too short

# Generate 3 random positions for character verification
# Positions are 1-based to match user expectations
positions = random.sample(range(1, len(password)+1), 3)

# Loop through each random position
for pos in positions:
    # Ask the user for the letter at the chosen position
    letter = input(f"Enter letter at position {pos}: ")
    
    # Check if the entered letter matches the password
    if letter == password[pos-1]:  # Convert 1-based to 0-based index
        print("Correct")
    else:
        print("Security check failed.")
        exit()  # Exit immediately if incorrect

# If all letters are correct
print("\nSecurity check passed.")
