#Shopping Bill Calculator USING FUNCTION
def calculate_bill(price,quantity):
    original_bill=price*quantity
    if original_bill>=1000:
        discount=original_bill*0.10
    else:
        discount=0
    total_bill=original_bill-discount
    print('original bill is :- ',original_bill)
    print('discount is :- ',discount)
    print('total bill is:- ',total_bill)
price= float(input('enter the price'))
quantity=int(input('enter quantity'))
calculate_bill(price,quantity)
