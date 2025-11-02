import json
import os

class User:
    def __init__(self, user_id, username, email, password, profile_info=None):
        self.user_id = user_id
        self.username = username
        self.email = email
        self.password = password
        self.profile_info = profile_info or {}

    def update_profile(self, info):
        self.profile_info.update(info)

    def view_profile(self):
        return {
            "user_id": self.user_id,
            "username": self.username,
            "email": self.email,
            "profile_info": self.profile_info
        } 
     
class Authentication:
    def __init__(self):
        self.is_logged_in = False
        self.login_attempts = 0

    def login(self, user, password):
        self.login_attempts += 1
        self.is_logged_in = (user.password == password)
        return self.is_logged_in

    def logout(self):
        self.is_logged_in = False 

DATA_FILE = "users.json"
def load_users():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r') as f:
        user_dicts = json.load(f)
        return [User(**ud) for ud in user_dicts]

def save_users(users):
    user_dicts = [
        {
            "user_id": u.user_id,
            "username": u.username,
            "email": u.email,
            "password": u.password,
            "profile_info": u.profile_info
        } for u in users
    ]
    with open(DATA_FILE, 'w') as f:
        json.dump(user_dicts, f, indent=4)

def add_user(users, username, email, password):
    user_id = len(users) + 1
    user = User(user_id, username, email,password)
    print(type(users), users)                     
    users.append(user)
    save_users(users)
    print(f"user '{username}' added successfully.")

def list_users(users):
    if not users:
        print("no userss found")
    for u in users:
        print(u.view_profile())

def update_user(users, username, info):
    for u in users:
        if u.username == username:
            u.update_profile(info)  
            save_users(users)
            print(f"profile updated for {username}.")
            return
    print(f"no user '{username}' found")

def delete_user(users, username):
    for u in users:
        if u.username == username:
            users.remove(u)
            save_users(users)
            print(f"user '{username}' deleted successfully.")
            return
    print(f"user '{username}' not found")   

def main():
    users = load_users()
    auth = Authentication()
    while True:
        print("\n1.Add user 2.List users 3.Update profile 4.Delete user 5.Login 6.Logout 7.Exit")
        choice = input("choose: ")
        if choice == '1':
            username = input("Username: ")
            email = input("Email: ")
            password = input("Password: ")
            add_user(users, username, email, password)
        elif choice == '2':
            list_users(users)
        elif choice == '3':
            username = input("Username to update: ")
            info = {}
            key = input("profile field: ")
            value = input("Value: ")
            info[key] = value
            update_user(users, username, info)
        elif choice == '4':
            username = input("Username to delete: ")
            delete_user(users, username)
        elif choice == '5':
            username = input("Username: ")
            password = input("Password: ")
            user = next((u for u in users if u.username == username), None)
            if user and auth.login(user, password):
                print("Login successful!")
            else:
                print("Login failed.")
        elif choice == '6':
            auth.logout()
            print("Logged out.")
        elif choice == '7':
            break

if __name__ == "__main__":
    main()        




