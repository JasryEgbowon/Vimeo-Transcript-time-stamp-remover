import re

passwords = ['ff', 'bypass']  # List of valid passwords
max_attempts = 3

def remove_timestamps(subtitle_text):
    # Pattern to match timestamps like "00:00:18.015 --> 00:00:19.145"
    timestamp_pattern = re.compile(r'\d{2}:\d{2}:\d{2}\.\d{3} --> \d{2}:\d{2}:\d{2}\.\d{3}')
    
    # Split the text into lines
    lines = subtitle_text.split('\n')
    
    cleaned_lines = []
    for line in lines:
        # Strip whitespace from the line to check if it's empty
        stripped_line = line.strip()
        
        # Skip lines that are just numbers (subtitle sequence numbers)
        if stripped_line.isdigit():
            continue
        # Skip lines that match the timestamp pattern
        if timestamp_pattern.match(stripped_line):
            continue
        # Skip empty lines
        if not stripped_line: # This is the added condition to remove empty lines
            continue
        # Otherwise keep the line
        cleaned_lines.append(line)
    
    # Join back the cleaned lines into one string
    return '\n'.join(cleaned_lines)

for attempt in range(max_attempts):
    ask_for_password = input("Please enter your password to retrieve information from this file: ")

    # Check if entered password matches any of the valid passwords
    if ask_for_password in passwords:
        print("Access granted")
        try:
            # This is where to put the file name!!!!!!
            # This is where to put the file name!!!!!!
            # This is where to put the file name!!!!!!
            # This is where to put the file name!!!!!!
            # This is where to put the file name!!!!!!
            # This is where to put the file name!!!!!!
            # This is where to put the file name!!!!!!
            # This is where to put the file name!!!!!!
            file_name = str(input("please enter the file name\n MAKE SURE THERE ARE NO SPACES AND IT ENDS WITH.txt "))
            if file_name.endswith(".txt"):
                print("Correct file_name format!")
            else:
                file_name += ".txt"
                print(f"Filename corrected to: {file_name}")

# Try to open the file

            with open(file_name, "r") as file:
                content = file.read()
                cleaned_content = remove_timestamps(content)
                print("\nCleaned content:\n")
                print(cleaned_content)
                ask = input("Task completed, \nPlease enter the enter Key to close the window")
        except FileNotFoundError:
            print(f"Error: File '{file_name}' not found.")
            
        break  # Exit the loop if password is correct
        
    else:
        remaining_attempts = max_attempts - (attempt + 1)
        print(f"Wrong password. You have {remaining_attempts} attempt(s) left.")

else:
    print("Access denied. Too many incorrect attempts.")
input("Press Enter to exit...")
