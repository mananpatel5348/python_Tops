"""
x : to create a blank file
"""

import os
if os.path.exists("blank.txt"):
    f = open("blank.txt","r")
    print("file opened !")
else:
    f = open("blank.txt","x")
    print("file created !")

f.close()