import unittest

from src.generator import compile_quiz_data


class QuizGeneratorTests(unittest.TestCase):
    def test_compile_quiz_data_returns_structured_output(self):
        quiz_text, context = compile_quiz_data("Football", "Easy")
        self.assertIn("Question:", quiz_text)
        self.assertIn("Correct Answer:", quiz_text)
        self.assertIn("Explanation:", quiz_text)
        self.assertIn("Football", context)


if __name__ == "__main__":
    unittest.main()
