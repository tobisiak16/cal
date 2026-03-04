print("witaj w kalkulator test 1.3.4")
print()


def cal(num1,sym,num2):

    if sym == "+":
        print("wynik:", int(num1) + int(num2))

    if sym == "-":
        print("wynik:", num1 - num2)

    if sym == "*":
        print("wynik:", int(num1) * int(num2))

    if sym == "/":
        print("wynik z ułamkiem:", num1 / num2)
        print()
        print("wynik z reszta:", num1 // num2)
        print("reszta:", num1 % num2)

    if sym == "^":
        print("wynik:", num1 ** num2)

    if sym == "=":
        print("tak?: ", num1 == num2)

    if sym == "<":
        print("tak?:", num1 < num2)

    if sym == ">":
        print("tak?:", num1 > num2)

    if sym == "<=":
        print("tak?:", num1 <= num2)

    if sym == ">=":
        print("tak?:", num1 >= num2)

    #if sym == "var":
        #print("var: ", num1, " = ", num2)
        #num1 = num2


    if not (sym == "+" or sym == "-" or sym == "*" or sym == "/" or sym == "^" or sym == "=" or sym == "<" or sym == ">" or sym == "<=" or sym == ">=" or sym == "var"):
        print("znak:", sym, "nie istnieje lub nie jest zaprogramowany. Podpowiedź: napisz znak z listy")


print("wpisz znaki takie jak:")
print("+, -, *, /, ^, =, <, >, <=, >= ")
cal(input("numer 1: "),input("symbol: "),input("numer 2: "))

