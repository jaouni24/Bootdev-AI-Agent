from functions.write_file import write_file

def run_tests():
    # Define test cases as tuples: (working_dir, file_path, content, description)
    test_cases = [
        (
            "calculator", 
            "lorem.txt", 
            "wait, this isn't lorem ipsum", 
            "Standard file write in working directory"
        ),
        (
            "calculator", 
            "pkg/morelorem.txt", 
            "lorem ipsum dolor sit amet", 
            "Nested file write in subdirectory"
        ),
        (
            "calculator", 
            "/tmp/temp.txt", 
            "this should not be allowed", 
            "Directory traversal guard (Should fail)"
        ),
    ]

    for i, (working_dir, file_path, content, description) in enumerate(test_cases, 1):
        print(f"--- Test Case {i}: {description} ---")
        print(f"Calling: write_file('{working_dir}', '{file_path}', ...)")
        
        # Execute the function and capture the output
        result = write_file(working_dir, file_path, content)
        print(f"Result:  {result}")
        print()


if __name__ == "__main__":
    run_tests()