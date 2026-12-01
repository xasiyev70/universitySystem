from dataclasses import dataclass, field


@dataclass
class Course: 
    courseID: str
    title: str
    teacher: object
    students: list = field(default_factory=list)


    def addStudent(self, student):
        if student not in self.students:
            self.students.append(student)


    def removeStudent(self, student):
        pass


    def __len__(self):
        pass