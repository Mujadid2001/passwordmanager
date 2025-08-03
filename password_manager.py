import random
import string
from datetime import datetime


class Manage_password:
    def add_password(self, db, user):
            password_type = input("Enter password type (website/application/game): ").lower()
            if password_type == 'website':
                password_instance = WebsitePassword()
            elif password_type == 'application':
                password_instance = AppPassword()
            elif password_type == 'game':
                password_instance = GamePassword()
            else:
                print("Invalid password type")
                return

            password_instance.collect_password_data(db, user)
    def generate_random_password(self, length=12):
        characters = string.ascii_letters + string.digits + string.punctuation
        return ''.join(random.choice(characters) for _ in range(length))
    
    def edit_password(self, db, user, password_id):
        password_data = db.get_passwords(user.id)
        for pwd in password_data:
            if pwd['Password Type'] == 'website':
                if pwd['Password ID'] == int(password_id):
                    print("Enter new details (press enter to keep current value):")
                    password_type = input(f"Enter password type (current: {pwd['Password Type']}): ").lower() or pwd['Password Type']
                    username = input(f"Enter the username for this password (current: {pwd['App Username']}): ") or pwd['App Username']
                    password = input("Enter the password or Enter g to generate a random one: ")
                    if password.lower() == 'g':
                        password = self.generate_random_password()
                        password=self.encrypt(password)
                    else:
                        self.check_strength(password)
                        password=self.encrypt(password)
                    website_name = input(f"Enter website name (current: {pwd['Website']}): ") or pwd['Website']
                    website_url = input(f"Enter website URL (current: {pwd['Website URL']}): ") or pwd['Website URL']
                    pwd = {
                        'password_type': password_type,
                        'app_username': username,
                        'app_password': password,
                        'website': website_name,
                        'website_url': website_url,
                        'date_created': pwd['Date Created'],
                        'date_last_updated': datetime.now()
                    }
                    db.edit_password(user, password_id, pwd)
                    print("Password updated successfully!")
                    return
            elif pwd['Password Type'] == 'application':
                if pwd['Password ID'] == int(password_id):
                    print("Enter new details (press enter to keep current value):")
                    password_type = input(f"Enter password type (current: {pwd['Password Type']}): ").lower() or pwd['Password Type']
                    username = input(f"Enter the username for this password (current: {pwd['App Username']}): ") or pwd['App Username']
                    password = input("Enter the password or Enter g to generate a random one: ")
                    if password.lower() == 'g':
                        password = self.generate_random_password()
                        password=self.encrypt(password)
                    else:
                        self.check_strength(password)
                        password=self.encrypt(password)

                    app_name = input(f"Enter application name (current: {pwd['Application Name']}): ") or pwd['Application Name']
                    pwd = {
                        'password_type': password_type,
                        'app_username': username,
                        'app_password': password,
                        'application_name': app_name,
                        'date_created': pwd['Date Created'],
                        'date_last_updated': datetime.now()
                    }
                    db.edit_password(user, password_id, pwd)
                    print("Password updated successfully!")
                    return
            elif pwd['Password Type'] == 'game':
                if pwd['Password ID'] == int(password_id):
                    print("Enter new details (press enter to keep current value):")
                    password_type = input(f"Enter password type (current: {pwd['Password Type']}): ").lower() or pwd['Password Type']
                    username = input(f"Enter the username for this password (current: {pwd['App Username']}): ") or pwd['App Username']
                    password = input("Enter the password or Enter g to generate a random one: ")
                    if password.lower() == 'g':
                        password = self.generate_random_password()
                        password=self.encrypt(password)
                    else:
                        self.check_strength(password)
                        password=self.encrypt(password)

                    game_name = input(f"Enter game name (current: {pwd['Game Name']}): ") or pwd['Game Name']
                    game_developer = input(f"Enter game developer (current: {pwd['Game Developer']}): ") or pwd['Game Developer']
                    pwd = {
                        'password_type': password_type,
                        'app_username': username,
                        'app_password': password,
                        'game_name': game_name,
                        'game_developer': game_developer,
                        'date_created': pwd['Date Created'],
                        'date_last_updated': datetime.now()
                    }
                    db.edit_password(user, password_id, pwd)
                    print("Password updated successfully!")
                    return
            print("Password not found")

    def delete_password(self, db, user, password_id):
        password_data = db.get_passwords(user.id)
        for pwd in password_data:
            if pwd['Password ID'] == int(password_id):
                db.delete_pwd(password_id)
            else:
                print("Password Id is not found.")
    def display_sorted_passwords(self, db, user):
        sorted_passwords = db.sort_pwd_by_lastUpdated(user.id)
        if sorted_passwords:
            print("\nPasswords sorted by last updated date:")
            for pwd in sorted_passwords:
                print("\nPassword Information:")
                for key, value in pwd.items():
                    print(f"{key}: {value}")
                print()
        else:
            print("No passwords found.")     
        
    def encrypt(self, password):
        """
        Custom encryption method using a basic shift cipher and padding.
        Takes plain text and returns encrypted text.
        """
        password_key = 43
        try:
            # Ensure the password length is a multiple of 16 characters (block size for AES, here we use 16 for simplicity)
            pad_length = 16 - (len(password) % 16)
            password = password + (" " * pad_length)  # Padding the password to be 16-byte aligned
            
            encrypted_password = ""
            for char in password:
                # Shift each character by the key (simple shift, can be customized)
                encrypted_char = chr((ord(char) + password_key) % 256)
                encrypted_password += encrypted_char
            
            # Return the encrypted password as a string (could also be base64, but here we just return the string)
            return encrypted_password
        except Exception as e:
            print(f"Error encrypting password: {e}")
            return None

    def decrypt(self, encrypted_password):
        """
        Custom decryption method that reverses the encryption process.
        Takes encrypted password and returns the original plain text.
        """
        password_key = 43
        try:
            decrypted_password = ""
            for char in encrypted_password:
                # Reverse the shift applied during encryption
                decrypted_char = chr((ord(char) - password_key) % 256)
                decrypted_password += decrypted_char
            
            # Remove padding (spaces) and return the original password
            return decrypted_password.rstrip()  # Remove trailing padding spaces
        except Exception as e:
            print(f"Error decrypting password: {e}")
            return None

    def check_strength(self, password):
        # Basic password strength check (can be expanded)
        if len(password) >= 8 and any(char.isdigit() for char in password) and any(char.isalpha() for char in password):
            print("Good! Your Password is strong.")
        else:
            print("Not Good! Your password is weak.")
            
class WebsitePassword(Manage_password):
    def collect_password_data(self, db, user):
        username = input("Enter the username for this password: ")
        password = input("Enter the password or Enter g to generate a random one: ")
        if password.lower() == 'g':
            password = self.generate_random_password()
            password = self.encrypt(password)
        else:
            self.check_strength(password)
            password = self.encrypt(password)
        
        website_name = input("Enter website name: ")
        website_url = input("Enter website URL: ")
        password_data = {
            'password_type': 'website',
            'app_username': username,
            'app_password': password,
            'website': website_name,
            'website_url': website_url,
            'date_created': datetime.now(),
            'date_last_updated': datetime.now()
        }
        db.save_password(user, password_data)
        print("Website password saved successfully!")

# Subclass for Application passwords
class AppPassword(Manage_password):
    def collect_password_data(self, db, user):
        username = input("Enter the username for this password: ")
        password = input("Enter the password or Enter g to generate a random one: ")
        if password.lower() == 'g':
            password = self.generate_random_password()
            password = self.encrypt(password)
        else:
            self.check_strength(password)
            password = self.encrypt(password)
        
        app_name = input("Enter application name: ")
        password_data = {
            'password_type': 'application',
            'app_username': username,
            'app_password': password,
            'application_name': app_name,
            'date_created': datetime.now(),
            'date_last_updated': datetime.now()
        }
        db.save_password(user, password_data)
        print("Application password saved successfully!")

# Subclass for Game passwords
class GamePassword(Manage_password):
    def collect_password_data(self, db, user):
        username = input("Enter the username for this password: ")
        password = input("Enter the password or Enter g to generate a random one: ")
        if password.lower() == 'g':
            password = self.generate_random_password()
            password = self.encrypt(password)
        else:
            self.check_strength(password)
            password = self.encrypt(password)
        
        game_name = input("Enter game name: ")
        game_developer = input("Enter game developer: ")
        password_data = {
            'password_type': 'game',
            'app_username': username,
            'app_password': password,
            'game_name': game_name,
            'game_developer': game_developer,
            'date_created': datetime.now(),
            'date_last_updated': datetime.now()
        }
        db.save_password(user, password_data)
        print("Game password saved successfully!")