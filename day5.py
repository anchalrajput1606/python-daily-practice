#storing subject name and marks in dictionary and evaluating the total and average of marks
marks = {}
for i in range(3):
    key=input("enter subject name:- ")
    string=input("enter marks ")
    value=int(string)
    marks[key]=value
print(marks)
print("total marks:- ",sum(marks.values()))
print("average marks:- ",sum(marks.values())/len(marks))
