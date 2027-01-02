#help client to generate password
import random

r="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
sp="!@#$%^&*()_+."
password=""
print("WE GENERATE PASSWORDS FOR ONLY THREE WEBSITES,such as amazon,google,flipcart!")
website=input("enter the website you want to generate the password for :")
def password_generating_process(r,sp,password,limit):
    for i in range(limit):
        ad=random.choice(r)+str(random.randint(0,9))+random.choice(sp)
        password+=ad
    return password


if website=="google":
    limit=4 #12 character
    print(f"Here is your password for {website}",password_generating_process(r,sp,password,limit))
    
if website=="amazon":
    limit=6 #18 character
    print(f"Here is your password for {website}",password_generating_process(r,sp,password,limit))

if website=="google":
    limit=7 #21 character
    print(f"Here is your password for {website}",password_generating_process(r,sp,password,limit))





