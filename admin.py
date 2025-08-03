from password_manager import Manage_password

class Admin():
    def __init__(self, id, username, password, role):
        self.id = id
        self.username = username
        self.password = password
        self.role = role

    def view_all_passwords(self, db):
        """View all passwords for all users in the system"""
        try:
            db.cursor.execute("""
                SELECT p.*, u.username as owner_username 
                FROM passwords p 
                JOIN users u ON p.user_id = u.id
            """)
            return db.cursor.fetchall()
        except Exception as e:
            print(f"Error fetching passwords: {e}")
            return None

    def delete_user_password(self, db, password_id):
        """Delete any password by password ID"""
        try:
            db.cursor.execute("DELETE FROM passwords WHERE password_id = ?", (password_id,))
            db.conn.commit()
            if db.cursor.rowcount > 0:
                print("Password deleted successfully!")
                return True
            else:
                print("Password ID not found.")
                return False
        except Exception as e:
            print(f"Error deleting password: {e}")
            return False

    def view_all_users(self, db):
        """View all users registered in the system"""
        try:
            db.cursor.execute("""
                SELECT u.id, u.username,COUNT(p.password_id) as password_count 
                FROM users u 
                LEFT JOIN passwords p ON u.id = p.user_id 
                GROUP BY u.id
            """)
            return db.cursor.fetchall()
        except Exception as e:
            print(f"Error fetching users: {e}")
            return None

    def get_user_passwords(self, db, user_id):
        """View all passwords for a specific user"""
        try:
            db.cursor.execute("""
                SELECT p.*, u.username 
                FROM passwords p 
                JOIN users u ON p.user_id = u.id 
                WHERE p.user_id = ?
            """, (user_id,))
            return db.cursor.fetchall()
        except Exception as e:
            print(f"Error fetching user passwords: {e}")
            return None

    
    def edit_AnyPassword(self, db):
        """Allow admin to select and edit any password from the database."""
        try:
            # Fetch all passwords
            db.cursor.execute("""
                SELECT p.password_id, p.app_password, u.username 
                FROM passwords p 
                JOIN users u ON p.user_id = u.id
            """)
            passwords = db.cursor.fetchall()
            
            if not passwords:
                print("No passwords found.")
                return False
            
            # Display passwords to the admin
            print("Available passwords:")
            for i, (password_id, app_password, username) in enumerate(passwords):
                print(f"{i + 1}. User: {username}, Password ID: {password_id}, Password: {app_password}")
            
            # Prompt the admin to select a password to edit
            selection = int(input("Select the number of the password you want to edit: ")) - 1
            
            if selection < 0 or selection >= len(passwords):
                print("Invalid selection.")
                return False
            
            selected_password = passwords[selection]
            password_id = selected_password[0]  # Get the password ID of the selected password
            
            # Prompt for the new password
            new_password = input("Enter the new password: ")
            password_manager= Manage_password()
            password_manager.check_strength(new_password)
            new_password=password_manager.encrypt(new_password)
            # Update the password in the database
            db.cursor.execute("""
                UPDATE passwords 
                SET app_password = ?, date_last_updated = datetime('now')
                WHERE password_id = ?
            """, (new_password, password_id))
            
            db.conn.commit()
            
            if db.cursor.rowcount > 0:
                print("Password updated successfully!")
                return True
            else:
                print("No changes made to the password.")
                return False
                
        except Exception as e:
            print(f"Error updating password: {e}")
            return False
            
            