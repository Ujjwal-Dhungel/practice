try:
    num=int(input("Enter a number"))
except ZeroDivisionError as e:
    print(e.message())
f=open("sample.txt","w")
f.write("This is line\n")
f.close()
print("Added line 2.")
file=open("sample.txt","r")
print("file opened is it closed?",file.closed)
print(file.read())
with open("sample.txt","r") as f:
    whole_text=f.read()
print(repr(whole_text))

