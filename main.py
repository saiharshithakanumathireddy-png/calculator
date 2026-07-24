import art
def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1-n2

def multiply(n1, n2):
    return n1*n2

def divide(n1,n2):
    return n1/n2

operation={
    "+":add,
    "-":subtract,
    "*":multiply,
    "/":divide
}
def calculator():
    should_ask=True
    count=0
    print(art.logo)
    n1=float(input("Enter your first number: "))
    while should_ask==True:
        for i in operation:
            print(i)

        operator=input("pick an operator of choice: ")
        if operator in operation:
            n2=float(input("Enter your second number: "))

            answer=operation[operator](n1,n2)
            print(f"{n1} {operator} {n2} = {answer}")

            exsisted_sum=input("Enter yes to continue or no to exit: ").lower()
            if exsisted_sum=="yes":
                n1=answer;
                count+=1
            else:
                n1=0;
                should_ask=False
                print("\n"*20)
                calculator()
        else:
            if count==0:
                print("Invalid operator") 
                calculator()
            else:
                print("Invalid operator,try again")
                should_ask=True

calculator()