print("=========================================================================")
print("              MATHEMATICS LEARNING TOOL                                  ")
print("=========================================================================")
def calculate_fact(n):
    if n<=1:
        return 1
    return n*calculate_fact(n-1)
#n=int(input("Enter a non negative integer:"))
#calculate_fact()

def fibo(n):
    if n==0 or n==1:
        return n
    return fibo(n-1)+fibo(n-2)
#n=int(input("Enter a number :"))


while True:
    print("Select an operation:")
    print("1. Calculate Factorial")
    print("2. Generate Fibonacci Series")
    print("3. Exit")
    choice=int(input("Enter your choice:"))
    if choice==1:
        n=int(input("Enter a non negative integer:"))
        if n<0:
            print("Please enter non negative number.")
        else:
            print(f"Factorial of {n}={calculate_fact(n)}")
    elif choice==2:
        n=int(input("Enter number of terms to generate:"))
        if n<=0:
            print("Please enter a positive number:")
        else:
            f=[]
            for i in range(n):
                f.append(fibo(i))    
            print(f"Fibonacci Series ({n} terms):{f}")
    elif choice==3:
        print("THANK YOU FOR USING THE MATHEMATICS LEARNING TOOL. GOODBYE!! <'__'>")
        break
    else:
        print("INVALID CHOICE.")    
        