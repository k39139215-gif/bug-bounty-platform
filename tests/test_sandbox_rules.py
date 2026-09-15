import unittest

class TestAstSandboxFilters(unittest.TestCase):
    def is_safe_code(self, source_code):
        forbidden_keywords = ['__import__', 'eval', 'exec', 'subprocess', 'pty']
        for kw in forbidden_keywords:
            if kw in source_code:
                return False
        return True

    def test_benign_algorithm_allowed(self):
        code = 'def two_sum(arr, target): return [i for i, x in enumerate(arr)]'
        self.assertTrue(self.is_safe_code(code))

    def test_os_exploit_blocked(self):
        code = '__import__("os").system("cat /etc/passwd")'
        self.assertFalse(self.is_safe_code(code))

if __name__ == '__main__':
    unittest.main()
