from functions.run_python_file import run_python_file

def run_tests():
    # 1. Test running main.py with no arguments (Usage instructions)
    print("--- Test Case 1: main.py (No Args) ---")
    res1 = run_python_file("calculator", "main.py")
    print(res1)
    print("\n" + "="*40 + "\n")

    # 2. Test running main.py with evaluation arguments
    print("--- Test Case 2: main.py with ['3 + 5'] ---")
    res2 = run_python_file("calculator", "main.py", ["3 + 5"])
    print(res2)
    print("\n" + "="*40 + "\n")

    # 3. Test running the internal calculator tests
    print("--- Test Case 3: running tests.py ---")
    res3 = run_python_file("calculator", "tests.py")
    print(res3)
    print("\n" + "="*40 + "\n")

    # 4. Test Directory Traversal Guard (Should fail)
    print("--- Test Case 4: Directory Traversal Error ---")
    res4 = run_python_file("calculator", "../main.py")
    print(res4)
    print("\n" + "="*40 + "\n")

    # 5. Test Nonexistent file (Should fail)
    print("--- Test Case 5: Missing File Error ---")
    res5 = run_python_file("calculator", "nonexistent.py")
    print(res5)
    print("\n" + "="*40 + "\n")

    # 6. Test Non-Python file (Should fail)
    print("--- Test Case 6: Invalid File Type Error ---")
    res6 = run_python_file("calculator", "lorem.txt")
    print(res6)
    print("\n" + "="*40 + "\n")


if __name__ == "__main__":
    run_tests()