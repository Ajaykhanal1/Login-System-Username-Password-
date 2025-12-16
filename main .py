correct_username="admin"
correct_password="123"

attempts =3
while attempts > 0:
    username= input("Enter username : ")
    password= input("Enter password : ")
    if username==correct_username and password==correct_password:
        print("Login Successfully!")
        break
    else:
        attempts-=1
        print("Invalid username and password")
        print("Attempts left :",attempts)

if attempts ==0:
    print("Account Locked. Too many failed attempts.")