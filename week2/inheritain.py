from course import Course
class languages(Course):
    def __init__(self, name, price, language):
        super().__init__(name, price)
        self.language = language

lang = languages("python", 49, "c++")
print(lang.language)