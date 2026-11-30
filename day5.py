#
marks = {}
for i in range(3):
    key=input("enter subject name:- ")
    string=input("enter marks ")
    value=int(string)
    marks[key]=value
print(marks)
print("total marks:- ",sum(marks.values()))
print("aversge marks:- ",sum(marks.values())/len(marks))
