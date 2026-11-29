try:
    num=int(input("Enter a number"))
    result=10/num
except ValueError:
    print("That is a valid number")
except ZeroDivisionError:
    print("you canot divide by 0")
else:
    print("Result:",result)
finally:
    print("finally run always")

#  except Exception as e:
# print("")
try:
    num=int("abc")
except Exception as e:
    print(e)