import secrets
import string
print("====RANDOM PASSWORD GENERATOR====")
while True:
  try:
    length=int(input("Enter password length(minimum 8): "))
    if length<8:
      print("Password must be at least 8 characters.")
      continue
    break
  except ValueError:
    print("please enter a valid number.")
characters=string.ascii_letters + string.punctuation
password=''.join(secrets.choice(characters) for _ in range(length))
print("\nYour generated password is:", password)
print("Password generated successfully!")
