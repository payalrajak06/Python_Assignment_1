val =0XCAFE
c=0
if val & 1:
    c=c+1
if val & 2:
    c=c+1
if val &4:
    c=c+1
if val & 8:
    c=c+1
if c >=3:
    print("T")
else:
    print("F")