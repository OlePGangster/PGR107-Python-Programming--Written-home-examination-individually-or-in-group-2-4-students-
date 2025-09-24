import string

def is_palindrome(text):
    # Converts the text to lowercase
    text = text.lower()

    # Removes all non-letter characters including spaces and punctuation.
    # Chose to exclude digits since none of the examples in the task included numbers.
    cleaned = ''.join(char for char in text if char.isalpha())

    # Checks if the cleaned text is equal to its reverse
    return cleaned == cleaned[::-1]

def main():
    user_input = input("Enter a string to check if it's a palindrome: ").strip()

    # If input is empty
    if not user_input:
        print("You entered an empty string. Please try again.")
        return
     
    # If input contains numbers
    if any(char.isdigit() for char in user_input):
        print("Input must not contain numbers. Please enter letters only.")
        return
    
    # Extracts only letters from the input (ignores spaces and punctuation)
    letters_only = ''.join(char for char in user_input if char.isalpha())

    # Requires at least two letters for it to be considered a valid palindrome
    if len(letters_only) < 2:
        print("Input must contain at least two letters.")
        return

    # Checks if it's a palindrome
    if is_palindrome(user_input):
        print(f'"{user_input}" is a palindrome!')
    else:
        print(f'"{user_input}" is not a palindrome.')

main()
