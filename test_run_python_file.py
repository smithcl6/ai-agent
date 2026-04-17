from functions.run_python_file import run_python_file

def main():
    print(run_python_file("calculator", "main.py"))
    print(run_python_file("calculator", "main.py", ["3 + 5"]))  # should be an ugly result
    print(run_python_file("calculator", "tests.py"))
    print(run_python_file("calculator", "../main.py"))  # expect error
    print(run_python_file("calculator", "nonexistent.py"))  # expect error
    print(run_python_file("calculator", "lorem.txt"))  # expect error

if __name__ == "__main__":
    main()