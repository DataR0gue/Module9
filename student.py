"""
* Name         : M9 T3: Unit Tests for a Class Assignment
* Author       : Joshua Bambrook
* Created      : 10/26/25
* Course       : CIS189
* IDE          : VS Code
* Description  : Student class with error handling 
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.       
"""
class Student:
    def __init__(self, lname, fname, major, gpa=0.0):
        if not lname.isalpha():
            raise ValueError("Ah Ah Ah, You didnt say the magic word!")
        if not fname.isalpha():
            raise ValueError("Ah Ah Ah, You didnt say the magic word!")
        if not major.isalpha():
            raise ValueError("Ah Ah Ah, You didnt say the magic word!")
        if not isinstance(gpa, float):
            raise ValueError("Pfft, Kid cant even read. Numbers bro. Use numbers.")
        if gpa < 0.0 or gpa > 4.0:
            raise ValueError("This is why youre failing.")
        
        self.last_name = lname
        self.first_name = fname
        self.major = major
        self.gpa = gpa

    def __str__(self):
        return f"{self.last_name}, {self.first_name} majoring in {self.major} with a grand gpa of {self.gpa}"
    
def main()
    guitargodschoolofrock1 = Student("Hendrix", "Jimi", "Fire accelerants For Electric Guitars", 4.0) 
    guitargodschoolofrock2 = Student("Clapton", "Eric", "The Art of Slowhand", 4.0)

    print(guitargodschoolofrock1)
    print(guitargodschoolofrock2)

if __name__ == "__main__":
    main()
