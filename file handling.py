# ==========================================
# File Handling & Exception Handling Assignment
# ==========================================

# Task 1: File Read & Write Challenge 🖋️
# Read from an existing file, modify content, and write to a new file.

def file_read_write(input_file, output_file):
    try:
        with open(input_file, "r") as f:   # read original file
            content = f.read()
        
        # Example modification: convert all text to uppercase
        modified_content = content.upper()

        with open(output_file, "w") as f:  # write to new file
            f.write(modified_content)

        print(f"✅ File '{input_file}' has been read and modified content written to '{output_file}'")

    except FileNotFoundError:
        print(f"❌ Error: File '{input_file}' not found.")
    except PermissionError:
        print(f"❌ Error: You don't have permission to read/write the file.")
    except Exception as e:
        print(f"❌ Unexpected Error: {e}")


# Task 2: Error Handling Lab 🧪
# Ask the user for a filename and handle errors gracefully.

def ask_and_process_file():
    filename = input("📂 Enter the filename to read: ").strip()
    output_file = "modified_" + filename

    file_read_write(filename, output_file)


# Run program
if __name__ == "__main__":
    ask_and_process_file()
