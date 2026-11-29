def total_bill(bill_amount, tip_perc):
    total = bill_amount * (1 + 0.01 * tip_perc)
    total = round(total, 2)
    print("please pay:",total)
    return total
 
total_bill(125, 10)
 
def sitting_arrangements(people):
    '''This is a function to find the number of seating arrangements for people.'''
    if people == 0 or people == 1:
        return 1
    else:
        return people * sitting_arrangements(people - 1)
 
print(sitting_arrangements,__doc__)
 
print("Sitting arrangements for 1 person:", sitting_arrangements(1))
print("Sitting arrangements for 2 people:", sitting_arrangements(2))
print("Sitting arrangements for 3 people:", sitting_arrangements(3))
print("Sitting arrangements for 5 people:", sitting_arrangements(5))
