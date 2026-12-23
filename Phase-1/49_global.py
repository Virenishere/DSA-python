# global keyword change global variable even if we inside on local scope

a = 89

def fun():
    global a
    a = 3
    print(a)

fun()
print(a)