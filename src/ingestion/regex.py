import re

regex = r"\d*/\d*"  
for t in ["3/53", "15/53", "120/200", "le ratio est de 15/53", "L.114-1"]:
    print(t, bool(re.fullmatch(regex, t)))