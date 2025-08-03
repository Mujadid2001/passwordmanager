from admin import Admin
from database import Database
from password_manager import Manage_password
from user import User


def register_user(db,password_manager):
        while True:
            username = input("Enter username: ")
            password = input("Enter password: ")
            password_manager.check_strength(password)
            password=password_manager.encrypt(password)
            
            try:
                result = db.register(username, password)
                if result:
                    print(f"User {username} registered successfully with ID {result}!")
                    break 
            except Exception as e:
                print(f"Error: {e}")
                print("User could not be registered. Please try again.\n")


def login_user(db,password_manager):
    username = input("Enter username: ")
    password = input("Enter password: ")
    if(username=="Admin0001" and password =="Good@Time$"):
        user = Admin(1,'Admin0001','Good@Time$', 'Admin')
        return user
        
    password=password_manager.encrypt(password)      
    user = db.login(username,password)
    if user:
        
        user=User(user.id, user.username, user.password, user.role)
    

        
        print(f"Login successful! Welcome {user.role} {user.username}.")
        return user
    else:
        print("Login failed!")
        return None

def show_admin_menu(user, db):
    while True:
        print("\n=== Admin Menu ===")
        print("1. View All Users")
        print("2. View All Passwords")
        print("3. Edit Any Password")
        print("4. Delete Any Password")
        print("5. Back to Main Menu")
        
        choice = input("Choose an option: ")
        
        if choice == '1':
            users = user.view_all_users(db)
            if users:
                print("\nAll Users:")
                for user in users:
                    print(f"ID: {user[0]}, Username: {user[1]}")
            else:
                print("No users found.")
                
        elif choice == '2':
            passwords = user.view_all_passwords(db)
            if passwords:
                print("\nAll Passwords:")
                for pwd in passwords:
                    print(f"\nPassword ID: {pwd[0]}")
                    print(f"User ID: {pwd[11]}")
                    print(f"Type: {pwd[1]}")
                    print(f"Username: {pwd[2]}")
                    print(f"Password: {pwd[3]}")
                    print(f"Last Updated: {pwd[10]}")
                chice = input("Hit 'S' to show Passwords in plain text: ")
                if chice.lower()=="s":
                    password_manager=Manage_password()
                    print("\nAll Passwords:")
                    for pwd in passwords:
                        decrypted_pass=password_manager.decrypt(pwd[3])
                        print(f"\nPassword ID: {pwd[0]}")
                        print(f"User ID: {pwd[11]}")
                        print(f"Type: {pwd[1]}")
                        print(f"Username: {pwd[2]}")
                        print(f"Password: {decrypted_pass}")
                        print(f"Last Updated: {pwd[10]}")
                    
                    
                
            else:
                print("No passwords found.")
                
        elif choice == '3':
            password_id = input("Enter password ID to edit: ")
            user.edit_AnyPassword(db)
            
        elif choice == '4':
            password_id = input("Enter password ID to delete: ")
            user.delete_user_password(db, password_id)
            
            
        elif choice == '5':
            break
        
        else:
            print("Invalid choice!")

def show_menu():
    print("\n***** WELCOME TO PASSWORD MANAGER *****")
    print("\n1. Register")
    print("2. Login")
    print("3. Exit")

def main():
    db = Database()
    password_manager = Manage_password()

    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == '1':
            register_user(db,password_manager)
        elif choice == '2':
            user = login_user(db,password_manager)
            if user:
                if user.role.lower() == 'admin':
                    show_admin_menu(user, db)
                else:    
                    while True:
                        print("\n1. Add Password")
                        print("2. View My Passwords")
                        print("3. Edit Password (Enter 2 to see password ID for this operation)")
                        print("4. Delete Password(Enter 2 to see password ID for this operation)")
                        print("5. Search Password by name of website/application/game")
                        print("6. Sort passwords by last updated")
                        print("7. Logout")
                        
                        sub_choice = input("Choose an option: ")

                        if sub_choice == '1':
                            password_manager.add_password(db, user)
                            
                        elif sub_choice == '2':
                            passwords = db.get_passwords(user.id)
                            print("\n Password Information:")
                            if passwords:
                                n=1
                                for entry in passwords:
                                    print(f"Sr{n}")
                                    for k,v in entry.items():
                                        print(f"{k}:{v}")
                                    n+=1
                                    print()
                                chice = input("Hit 'S' to show Passwords in plain text: ")
                                if chice.lower() == "s":
                                    n=1
                                    for entry in passwords:
                                        entry["App Password"]=password_manager.decrypt(entry["App Password"])
                                        print(f"Sr{n}")
                                        for k,v in entry.items():
                                            print(f"{k}:{v}")
                                        n+=1
                                        print()
                                        
                            else:
                                print("No passwords found.")
                                
                        elif sub_choice == '3':
                            password_id = input("Enter password ID to edit: ")
                            password_manager.edit_password(db, user, password_id)
                        
                        elif sub_choice == '4':
                            password_id = input("Enter password ID to delete: ")
                            password_manager.delete_password(db, user, password_id)
                        elif sub_choice == '5':
                            search_term=input("Enter name of website/application/game to search: ")
                            results=db.search_passwords(user.id,search_term)
                            for entry in results:
                                print(f"Sr{n}")
                                for k,v in entry.items():
                                    print(f"{k}:{v}")
                                n+=1
                                print()
                            chice = input("Hit 'S' to show Passwords in plain text: ")
                            if chice.lower()== "s":
                                for entry in results:
                                        entry["App Password"]=password_manager.decrypt(entry["App Password"])
                                        print(f"Sr{n}")
                                        for k,v in entry.items():
                                            print(f"{k}:{v}")
                                        n+=1
                                        print()
                        elif sub_choice == '6':
                            password_manager.display_sorted_passwords(db, user)
                        
                        elif sub_choice == '7':
                            print(f"Logout successful! Goodbye {user.username}.")
                            break 
                        
                        else:
                            print("Invalid choice")
        elif choice == '3':
            db.close()
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
