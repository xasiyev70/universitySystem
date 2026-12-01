from models.student import Student
from models.teacher import Teacher
from models.course import Course
from models.enrollment import Enrollment


class University:
    def __init__(self, name):
        self.name = name

        self.students = []
        self.teachers = []
        self.courses = []
        self.enrollments = []

 
    def addStudent(self, student):
        if student not in self.students:
            self.students.append(student)

    def addTeacher(self, teacher):
        if teacher not in self.teachers:
            self.teachers.append(teacher)

    def addCourse(self, course):
        if course not in self.courses:
            self.courses.append(course)

    def showStudents(self):
        for student in self.students:
            print(student)

    def showTeachers(self):
        for teacher in self.teachers:
            print(teacher)

    def showCourses(self):
        for course in self.courses:
            print(course)

    def findStudent(self, studentID):
        for student in self.students:
            if student.studentID == studentID:
                return student
        return None

    def findCourse(self, courseID):
        for course in self.courses:
            if course.courseID == courseID:
                return course
        return None

    def findTeacher(self, teacherID):
        for teacher in self.teachers:
            if teacher.teacherID == teacherID:
                return teacher
        return None
    
    def enrollStudent(self, student, course):
        if student in self.students and course in self.courses:
            enrollment = Enrollment(student, course)
            self.enrollments.append(enrollment)

    def showEnrollments(self):
        for enrollment in self.enrollments:
            print(enrollment)

    def removeStudent(self, student):
        if student in self.students:
            self.students.remove(student)