from functions.get_files_content import get_file_content

def run_tests():
    # 1. Test lorem.txt for truncation and length
    print("--- Testing lorem.txt ---")
    result_lorem = get_file_content("calculator", "lorem.txt")
    print(f"lorem.txt length: {len(result_lorem)}")
    print(f"lorem.txt truncated: {'truncated' in result_lorem}")
    print()

    # 2. Test main.py
    print("--- Testing main.py ---")
    result_main = get_file_content("calculator", "main.py")
    print(result_main)
    print()

    # 3. Test pkg/calculator.py
    print("--- Testing pkg/calculator.py ---")
    result_pkg = get_file_content("calculator", "pkg/calculator.py")
    print(result_pkg)
    print()

    # 4. Test binary file handling (/bin/cat) -> Should return an error string
    print("--- Testing /bin/cat (Binary Error) ---")
    result_bin = get_file_content("calculator", "/bin/cat")
    print(result_bin)
    print()

    # 5. Test non-existent file -> Should return an error string
    print("--- Testing pkg/does_not_exist.py (Missing Error) ---")
    result_missing = get_file_content("calculator", "pkg/does_not_exist.py")
    print(result_missing)
    print()


if __name__ == "__main__":
    run_tests()
