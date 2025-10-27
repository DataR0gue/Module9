"""
* Name         : M9 T3: Unit Tests for a Class Assignment
* Author       : Joshua Bambrook
* Created      : 10/26/25
* Course       : CIS189
* IDE          : VS Code
* Description  : Student class test.
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.       
"""

import unittest
from student import student

class StudentTestCase(unittest.TestCase):
    def setUp(self):
        self.student = Student("Page", "Jimmy", "12 String Acoustics", 3.5)
    def tearDown(self):
        del self.student

    def test_object_created_required_attributes(self): 
        student = Student("Page", "Jimmy", "12 String Acoustics")
        self.assertEqual(student.last_name, "Page")
        self.assertEqual(student.first_name, "Jimmy")
        self.assertEqual(student.major, "12 String Acoustics")
        self.assertEqual(student.gpa, 0.0)

    def test_object_created_all_attributes(self):
        self.assertEqual(self.student.last_name, "Page")
        self.assertEqual(self.student.first_name, "Jimmy")
        self.assertEqual(self.student.major, "12 String Acoustics")
        self.assertEqual(self.student.gpa, 2.4)

    def test_student_str(self):
        self.assertEqual(str(self.student), "Page, Jimmy majoring in 12 String Acoustics with a grand gpa of 2.4")

    def test_object_not_created_error_last_name(self):
        with self.assertRaises(ValueError):
            Student("666","Jimmy", "12 String Acoustics", 4.0)

    def test_object_not_created_error_first_name(self):
        with self.assertRaises(ValueError)
            Student("Page","666", "12 String Acoustics", 4.0)

    def test_object_not_created_error_major(self):
        with self.assertRaises(ValueError)
            Student("Page", "Jimmy", "666", 4.0)

    def test_object_not_created_error_gpa_type(self):
        with self.assertRaises(ValueError)
            Student("Page", "Jimmy", "12 String Acoustics", "Orange Amplifiers")

    def test_object_not_created_error_gpa_range(self):
        with self.assertRaises(ValueError)
            Student("Page", "Jimmy","12 String Acoustics", 100.0)

if__name__ == '__main__':
    unittest.main()


