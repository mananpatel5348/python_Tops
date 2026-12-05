s1 = "python"

# ye most imp he for interview ki string ko reverce kese karte he toh ye yad rakhna he 

print(s1[::1])

print(s1[::-1])

# chech string is palindrom or not

rev = s1[::-1]
if s1 == rev:
    print("palindrom")
else:
    print("not a palindrom")
