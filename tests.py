from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file


def main():
    # inputs = [
    #     ("calculator", "."),
    #     ("calculator", "pkg"),
    #     ("calculator", "/bin"),
    #     ("calculator", "../")
    # ]

    # print("Test for get_file_info")
    # for inp in inputs:
    #     print(f"input: {inp}, output:")
    #     print(get_files_info(*inp))

    # inputs = [
    #     # ("calculator", "lorem.txt"),
    #     ("calculator", "main.py"),
    #     ("calculator", "pkg/calculator.py"),
    #     ("calculator", "/bin/cat"),
    #     ("calculator", "pkg/does_not_exist.py")
    # ]

    # print("Test for get_file_content")
    # for inp in inputs:
    #     print(f'inputs: {inp}, output:')
    #     print(get_file_content(*inp))

    # inputs = [
    #     ("calculator", "lorem.txt", "wait, this isn't lorem ipsum"),
    #     ("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
    #     ("calculator", "/tmp/temp.txt", "this should not be allowed")
    # ]

    # print("Test for write_file")
    # for inp in inputs:
    #     print(f'inputs: {inp}, output:')
    #     print(write_file(*inp))

    inputs = [
        ("calculator", "main.py"),
        ("calculator", "main.py", ["3 + 5"]),
        ("calculator", "tests.py"),
        ("calculator", "../main.py"),
        ("calculator", "nonexistent.py")
    ]

    print("Test for run_python_file")
    for inp in inputs:
        print(f"inputs: {inp}, outputs: ")
        print(run_python_file(*inp))

if __name__ == "__main__":
    main()