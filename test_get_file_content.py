from functions.get_file_content import get_file_content


def main():
    # happy path
    result = get_file_content("calculator", "lorem.txt")
    print(f"lorem.txt length: {len(result)}")
    print(f"lorem.txt truncated: {'truncated' in result}")

    # errors
    res1 = get_file_content("calculator", "main.py")
    print(res1)
    res2 = get_file_content("calculator", "pkg/calculator.py")
    print(res2)
    res3 = get_file_content("calculator", "/bin/cat")
    print(res3)
    res4 = get_file_content("calculator", "pkg/does_not_exist.py")
    print(res4)

if __name__ == "__main__":
    main()
