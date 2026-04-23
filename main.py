from file_operations import rename_files, sort_files, clean_empty_files
from logger_config import setup_logger

def menu():
    print("\n--- File Automation Tool ---")
    print("1. Rename Files")
    print("2. Sort Files")
    print("3. Clean Empty Files")
    print("4. Exit")

def main():
    setup_logger()

    while True:
        menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            path = input("Enter folder path: ")
            prefix = input("Enter prefix: ")
            rename_files(path, prefix)

        elif choice == "2":
            path = input("Enter folder path: ")
            sort_files(path)

        elif choice == "3":
            path = input("Enter folder path: ")
            clean_empty_files(path)

        elif choice == "4":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()