User = input("Create a User Name:")
cp =input("Create a Passsword:")

for i in range(1,4):
    un = input("Enter the user name:")
    ep=input("Enter the login password:")
   
    if(cp==ep and User==un):
        print("Login Sucessful")
        break;
    else:
        print("Login Unsucessful")
else:
    (print("Too many attempts"))