#Generate Your own story
name = input("Name:")
Age =int(input("Age:"))
Hobbies = []
No_of_hobbies=int(input("Enter number of hobbies you know:"))
for i in range(No_of_hobbies):
    h=input()
    Hobbies.append(h)
Dream_job = input("Enter your dream job:")
Expected_Earning= int(input("Enter the amount you are expecting to earn:"))
current_progress=input("current_progresss:")
life_lesson=input("what have you planned to learn:")
Believe = input("what is your belief state right now:")

print(f"""
      Hi!,My name is {name} and I am {Age} years old.
      Some of my Hobbies are {Hobbies}.
      I have a biggest dream to get placed in {Dream_job}, and I expect to earn {Expected_Earning}.
      The current situation in one word is {current_progress} but I have learned a lesson that is {life_lesson} and I still believe that {Believe}!
      """)

