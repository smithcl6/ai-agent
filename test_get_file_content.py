from functions.get_file_content import get_file_content

def main():
    print(f"{get_file_content("calculator", "main.py")}")
    print(f"{get_file_content("calculator", "pkg/calculator.py")}")
    print(f"{get_file_content("calculator", "/bin/cat")}")
    print(f"{get_file_content("calculator", "pkg/does_not_exist.py")}")

if __name__ == "__main__":
    main()