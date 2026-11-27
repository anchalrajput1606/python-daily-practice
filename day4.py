# stroing marks in list and then displaying the total and average of the marks

list=[]
for i in range(5):
    marks = int(input("enter the marks"))
    list.append(marks)
print(list)
total=sum(list)
ave= total/len(list)
print(total)
print(ave)
print(max(list))
print(min(list))
