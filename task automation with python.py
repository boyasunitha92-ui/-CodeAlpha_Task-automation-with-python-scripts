
import re
import os

def extract_emails():

    # Input and output file names
    input_file = "input.txt"
    output_file = "emails.txt"

    # Check whether input file exists
    if not os.path.exists(input_file):
        print("Error: Input file not found!")
        return

    try:
        # Read the input file
        with open(input_file, "r") as file:
            text = file.read()

        # Find email addresses using regular expressions
        emails = re.findall(
            r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
            text
        )

        # Remove duplicate emails
        emails = list(dict.fromkeys(emails))

        # Save extracted emails to output file
        with open(output_file, "w") as file:
            for email in emails:
                file.write(email + "\n")

        # Display result
        print("Email extraction completed successfully!")
        print("Total emails found:", len(emails))
        print("Emails saved in:", output_file)

        if len(emails) == 0:
            print("No email addresses found.")

    except Exception as e:
        print("An error occurred:", e)


# Run the program
if __name__ == "__main__":
    extract_emails()
