# creating Student Result Management program using class and functions
class student():
    def __init__(self, student_name):
        self.name4=name
    def calculate_average(self,python,maths,networks):
        self.python=python
        self.maths=maths
        self.networks=networks
        self.total=self.python+self.maths+self.networks
        self.average=self.total/3
    def display_result(self):
        print("student name is :- ",self.name)
        print("total marks :- ",self.total)
        print("average marks :- ",self.average)
name=input('enter student name')
python=int(input('enter python marks'))
maths=int(input('enter maths marks'))
networks=int(input('enter networks marks'))
student1=student(name)
student1.calculate_average(python,maths,networks)
student1.display_rtesult()
