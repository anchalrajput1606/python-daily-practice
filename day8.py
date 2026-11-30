# Safe Calculator program using try catch concept
def calculator():
    while True:
        try:
            a=float(input('enter the first value'))
            b=float(input('enter the second value'))
            operation=input('select operation :- +,-,/,* ')
            if operation=='+':
                print('sum of the numbers is:- ',a+b)
            elif operation=='-':
                print('subtraction of the numbers is:- ',a-b)
            elif operation=='/':
                print('division of the numbers is:- ',a/b)
            elif operation=='*':
                print("multiplication of rhe numbers is:- ",a*b)
            else:
                print('enter a valid operation')
        except ZeroDivisionError:
            print('Error:- cannot divide by zero')
        except ValueError:
            print('Error:- enter a valid number')
            

        finally:
            print('done')
        a=input('dou you want t exit? ')
        if a=='yes'or'y':
            break
calculator()
