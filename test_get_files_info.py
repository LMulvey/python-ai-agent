# calculator/tests.py

import unittest

from functions.get_files_info import get_files_info


class TestGetFilesInfo(unittest.TestCase):
    def setUp(self) -> None:
        self.method = get_files_info

    def test_cwd(self) -> None:
        result = self.method("calculator", ".")
        print("Result for current directory:")
        print(result)

    def test_fail(self) -> None:
        result = self.method("calculator", "pkg")
        print("Result for current directory:")
        print(result)

    def test_relative(self) -> None:
        result = self.method("calculator", "/bin")
        print("Result for current directory:")
        print(result)

    def test_back_relative(self) -> None:
        result = self.method("calculator", "../")
        print("Result for current directory:")
        print(result)

if __name__ == "__main__":
    unittest.main()
