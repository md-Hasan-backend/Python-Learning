NAME1 = input("ENTER YOUR NAME : ")
PASSWORD = input("ENTER YOUR PASSWORD : ")

print("WELLCOM!.....",NAME1)
print("WE SAVE YOUR ",[PASSWORD],"PASSWORD !")

AGE = int(input("ENTER YOUR AGE : "))
print("MY AGE",AGE)

NAME2 = input("ENTER YOUR NAME: ")
COUNTRY = "BANGLADESH"
STUDENT = bool(input("STUDENT STATUS : "))

print("USER NAME IS",NAME2+"."+"AND",NAME2,"COMING FROM",COUNTRY +"."+"AND STUDENT STATUS IS",STUDENT)

AGE = int(input(("ENTER YOUR AGE : ")))
if AGE >= 18:
    print("YOU ARE A ADULT.")
else:
    print("YOU ARE MINOR !")

NAME = input("ENTER YOUR NAME : ")
DATA_LIST = ["LEJA,SUMON,ALAMIN,",NAME1,NAME2]
if NAME in DATA_LIST:
    print("ALREDY USER.")
else:
    print("PLZ..LOGIN FIRST !")
    
