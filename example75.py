import os

if os.path.exists("myfolder"):
    print("folder already exixt")
else:
    print("need to create new folder")
    os.mkdir("myfolder")

print("------------------------------------------------")

# folder remove karne ke liye

import os

if os.path.exists("myfolder"):
    os.rmdir("myfolder")
    print("successfully folder removed !")
else:
    print("folder does not exists")
