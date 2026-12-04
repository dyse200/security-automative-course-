"""Automated tests using fictional passwords only."""
import unittest
from password_checker import assess


class PasswordTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(assess(''), ('Weak', [
            'Use at least 12 characters.', 'Add an uppercase letter.',
            'Add a lowercase letter.', 'Add a number.',
            'Add a special character.']))

    def test_short(self):
        self.assertEqual(assess('Aa1!')[0], 'Weak')

    def test_moderate(self):
        self.assertEqual(assess('Example123')[0], 'Moderate')

    def test_strong(self):
        self.assertEqual(assess('Demo!Example42'), ('Strong', []))

    def test_space_not_special(self):
        self.assertIn('Add a special character.', assess('Example 12345')[1])

    def test_missing_number(self):
        self.assertIn('Add a number.', assess('Example!Letters')[1])

    def test_boundary(self):
        self.assertEqual(assess('Abcdefghij1!')[0], 'Strong')
        self.assertEqual(assess('Abcdefghi1!')[0], 'Moderate')


if __name__ == '__main__':
    unittest.main()
