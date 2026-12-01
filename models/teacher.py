from person import Person


class Teacher(Person):
    teacherCount = 0

    def __init__(self, name, surname, age, teacherID, salary):
        super().__init__(name, surname, age)
        self.teacherID = teacherID
        self.__salary = salary 
        self.courses = []

        Teacher.teacherCount += 1

    @property
    def salary(self):
        return self.__salary
    @salary.setter
    def salary(self, value):
        if value < 0:
            return "salary cannot be negative"
    def addCourse(self, course):
        if course not in self.courses:
            self.courses.append(course)
    def __str__(self):
        return f"Teacher: {self.name} {self.surname} ID: {self.teacherID} Salary: {self.__salary}"
    @classmethod
    def getTeacherCount(cls):
        return cls.teacherCount