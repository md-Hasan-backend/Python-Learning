MASSAGE1 = "       HELLO!   "
print(MASSAGE1.lstrip())
MASSAGE2 = "HELLO!   "
print(MASSAGE2.rstrip())
MASSAGE3 = "   HELLO!   ".strip()
print(MASSAGE3)
MASSAGE4 = "##HELLO!##".strip("#")
print(MASSAGE4)
MASSAGE5 = len("    HELLO".strip())
print(MASSAGE5)
GOOGLE = "EmAIL  ".lower().strip()
SEARCH = "emaiL".lower().strip()
if GOOGLE == SEARCH:
    print(True)
else:
    print(False)
    