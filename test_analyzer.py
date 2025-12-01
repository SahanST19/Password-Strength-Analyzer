import unittest
from analyzer import calculate_entropy, detect_patterns, generate_suggestions, calculate_score

class TestAnalyzer(unittest.TestCase):

    def test_entropy(self):
        self.assertEqual(calculate_entropy(""), 0)
        # "a" -> pool 26 -> 1 * log2(26) ~= 4.7
        self.assertAlmostEqual(calculate_entropy("a"), 4.70, delta=0.1)
        # "123456" -> pool 10 -> 6 * log2(10) ~= 19.93
        self.assertAlmostEqual(calculate_entropy("123456"), 19.93, delta=0.1)

    def test_patterns(self):
        self.assertIn("Commonly used password detected.", detect_patterns("password"))
        self.assertIn("Contains repeated characters (e.g., 'aaa').", detect_patterns("aaabbb"))
        self.assertIn("Contains only numbers.", detect_patterns("123456"))
        self.assertIn("Contains sequential numbers.", detect_patterns("123"))

    def test_suggestions(self):
        weaknesses = ["Password is too short (less than 8 characters)."]
        suggestions = generate_suggestions("short", weaknesses)
        self.assertIn("Increase the length to at least 12 characters.", suggestions)
        
        suggestions = generate_suggestions("password", [])
        self.assertIn("Add uppercase letters.", suggestions)

    def test_score(self):
        # Weak password
        entropy = 10
        weaknesses = ["weak"]
        score = calculate_score(entropy, weaknesses)
        self.assertEqual(score, 0) # 10 - 10 = 0
        
        # Strong password
        entropy = 100
        weaknesses = []
        score = calculate_score(entropy, weaknesses)
        self.assertEqual(score, 100)

if __name__ == '__main__':
    unittest.main()
