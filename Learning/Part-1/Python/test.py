

def add(a,b):
    result = a+b
    print( str(a) +  " + " +str(b )+ " = "+ str(result) )
def substract(a,b):
    result = a-b
    print( str(a) +  " - " +str(b )+ " = "+ str(result) )
def multiply(a,b):
    result = a*b
    print( str(a) + " * " +str(b )+ " = "+ str(result) )
def divide(a,b):
    if(b != 0):
        result = a/b
        print( str(a) + " / " +str(b )+" = "+ str(result) )
    else: 
        print("float division by zero")
        print( str(a) + " / " +str(b )+" = "+ "None" )
def power(a,b):
    result = a**b
    print( str(a) + " ^ " +str(b )+ " = "+ str(result) )
def reminder(a,b):
    result = a%b
    print( str(a) + " % " +str(b )+ " = "+ str(result) )
def select_op(choice):
    if(choice == '#'):
        return -1
    elif(choice == '$'):
        return 1
    elif choice in ('+', '-', '*', '/', '^', '%'):
        return 0
    else:
         print("Unrecognized operation")

        
def other(choice,a,b):        
    if(choice == '+'):
        add(a,b)
    elif(choice == '-'):
        substract(a,b)
    elif(choice == '*'):
        multiply(a,b)
    elif(choice == '/'):
        divide(a,b)
    elif(choice == '^'):
        power(a,b)
    elif(choice == '%'):
        reminder(a,b)
    elif(choice == '#'):
        return -1
    elif(choice == '$'):
        return 1



if __name__ == '__main__':
    while True:
        print("Select operation.")
        print("1.Add      : + ")
        print("2.Subtract : - ")
        print("3.Multiply : * ")
        print("4.Divide   : / ")
        print("5.Power    : ^ ")
        print("6.Remainder: % ")
        print("7.Terminate: # ")
        print("8.Reset    : $ ")

        # take input from the user
        try:
            choice = input("Enter choice(+,-,*,/,^,%,#,$): ")
        except EOFError:
            break
        print(choice)
        op_status = select_op(choice)
        if op_status == -1:
        #program ends here
            print("Done. Terminating")
            break
        elif op_status == 0:
            c1 = True
            c2 = False
            while c1:
                try:
                    a = input("Enter first number: ")
                except EOFError:
                    c1 = False
                    break
                print(a)
                try:
                    a = float(a)
                    c1 = False
                    c2 = True

                except ValueError:
                    if a.endswith('$'):
                        choice = '$'
                        select_op(choice)
                        b = "1"
                        break
                    elif a.endswith('#'):
                        print("Done. Terminating")
                        raise SystemExit(0)
                    else:
                        print("Not a valid number,please enter again")
                        c1 = True
            while c2:
                try:
                    b = input("Enter second number: ")
                except EOFError:
                    c2 = False
                    break
                print(b)
                try:
                    b = float(b)
                    c2 = False

                except ValueError:
                    if b.endswith('$'):
                        choice = '$'
                        select_op(choice)
                        b = "1"
                        break
                    elif b.endswith('#'):
                        print("Done. Terminating")
                        raise SystemExit(0)
                    else:
                        print("Not a valid number,please enter again")
                        c2 = True
            if not c1 and not c2:
                other(choice, a, b)
        elif op_status == 1:
            continue
