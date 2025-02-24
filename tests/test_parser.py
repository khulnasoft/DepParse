import unittest
from parser.parser import parse_dependencies

class TestParser(unittest.TestCase):
    def test_parse_dependencies(self):
        result = parse_dependencies("path/to/package.json")
        self.assertIn("dependencies", result)

if __name__ == "__main__":
    unittest.main()
