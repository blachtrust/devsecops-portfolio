import unittest
from app import greet, response_for
class TestApp(unittest.TestCase):
   def test_greeting(self):
      self.assertEqual(
         greet("Student"),
         "Hello, Student! Welcome to DevSecOps Lesson 8.",
      )
   def test_health(self):
      self.assertEqual(response_for("/health"), (200, "OK\n"))
   def test_unknown_path(self):
      self.assertEqual(response_for("/missing"), (404, "Not found\n"))
if __name__ == "__main__":
   unittest.main()

