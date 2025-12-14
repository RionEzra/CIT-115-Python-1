#get float input
def getFloatInput(prompt):
    
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Input a number that is greater than 0.")
            else:
                return value
        except ValueError:
            print("Input a number that is greater than 0.")


def getMedian(values):
    
    values.sort()
    count = len(values)
    middle = count // 2

    if count % 2 == 1:
        return values[middle]
    else:
        return (values[middle - 1] + values[middle]) / 2


def main():
    sales = []

    while True:
        #sales value
        sale = getFloatInput("Enter property sales value: ")
        sales.append(sale)

        #continue prompt
        while True:
            choice = input("Enter another value Y or N: ").upper()
            if choice == "Y":
                break
            elif choice == "N":
                break
            else:
                continue

        if choice == "N":
            break

    #sort values
    sales.sort()

    #output each property value
    for i in range(len(sales)):
        print(f"Property {i + 1} $ {sales[i]:,.2f}")

    #calculations
    minimum = min(sales)
    maximum = max(sales)
    total = sum(sales)
    average = total / len(sales)
    median = getMedian(sales)
    commission = total * 0.03

    #output
    print(f"Minimum:    $ {minimum:,.2f}")
    print(f"Maximum:    $ {maximum:,.2f}")
    print(f"Total:      $ {total:,.2f}")
    print(f"Average:    $ {average:,.2f}")
    print(f"Median:     $ {median:,.2f}")
    print(f"Commission: $ {commission:,.2f}")


#call main function
main()
