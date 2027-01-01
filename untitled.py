import sys
username = input("Enter a username: ")
password = input("Enter a password: ")
print("Log in")
lUsername = input("Enter your username: ")
lPassword = input("Enter your password, " + lUsername + ": ")
if str.lower(lUsername) == str.lower(username):
  print()
else:
  print("Username or password is incorrect")
  sys.exit()
if str.lower(lPassword) == str.lower(password):
  print("Welcome " + username)
else:
  print("Username or password is incorrect")