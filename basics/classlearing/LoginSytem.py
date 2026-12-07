users = {
    "admin":"12345",
    "ebedi":"password123",

}

username = input("Enter your user name:")
password = input("Enter your password:")

if username in users and users[username]==password:
    print(f"Login success full welcome {username}")
else:
    print("invalid user name or password ")