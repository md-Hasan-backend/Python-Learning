DATE = "5/29/2026"
print(DATE.replace("/","-"))

TIME = "10:57"
print(TIME.replace(":","-"))

#REMOVE SPCIAL CHARECTERS
GMAILE = "MARK$_AN^TONY#GEMIL,COM"
MODYFY = GMAILE.replace("$","")#CHANGE NOTHING
MODYFY = MODYFY.replace("_","-")
MODYFY = MODYFY.replace("^","")
MODYFY = MODYFY.replace("#","@")
MODYFY = MODYFY.replace(",",".")
print(MODYFY)

#SHORTCUT
DATA = "MARK$_AN^TONY#GEMIL,COM"
print(DATA.replace("$","").replace("_","-").replace("^","").replace("#","@").replace(",","."))

NAME = "JAMAL"
NAME2 = NAME.replace("JAMAL","KAMAL")

print(NAME2+"RAHAMAN")

text = "+49 (176) 123-4567"
print(text.replace("+","00").replace(" ","").replace(")","").replace("-","").replace("(",""))

data = "968-Maria, ( D@t@ Engineer);; 27y "
text = data.replace("968","NAME ").replace("-",": ").replace("@","a").replace("(","ROLE :").replace(")",",").replace(";;"," age :").replace("y","")
CHANGE = data.replace("968-","").replace(",","").replace("(","").replace("@","a").replace(")","").replace(";","").replace("y","")

word = CHANGE.split()
text1 = word[0]
text2 = word[1]
text3 = word[2]
text4 = word[3]
print(text)
print(f"NAME : {text1}, ROLE : {text2} {text3}, age : {text4}")


MOBILE_NUMBER = input("ENTER YOUR MOBILE NUMBER : ").replace("!","").replace("@","").replace("$","").replace("#","").replace("%","").replace("&","").replace("*","").replace("/","").replace("+","").replace("-","").replace("<","").replace(">","").replace("^","").replace("?","").replace("(","").replace(")","").replace("=","").replace("{","").replace("}","").strip()

if len(MOBILE_NUMBER) == 11 and MOBILE_NUMBER.startswith("01"):
    print(MOBILE_NUMBER,"THIS NUMBER ACECPTED")
else:
    print(MOBILE_NUMBER,"MOBILE_NUMBER IS WRONG!")
