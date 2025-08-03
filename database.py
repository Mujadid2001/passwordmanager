import sqlite3
from user import User

class Database:
    def __init__(self, db_name="password_manager.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_tables()
        self.create_admin()
        

    def create_tables(self):
        try:
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE,
                    password TEXT NOT NULL,
                    role TEXT NOT NULL DEFAULT 'user'
                )
            """)
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS passwords (
                    password_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    password_type TEXT NOT NULL,
                    app_username TEXT NOT NULL,
                    app_password BLOB NOT NULL,
                    website TEXT,
                    website_url TEXT,
                    application_name TEXT,
                    game_name TEXT,
                    game_developer TEXT,
                    date_created TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    date_last_updated TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    user_id INTEGER NOT NULL,
                    FOREIGN KEY (user_id) REFERENCES users (id)
                )
            """)
            self.conn.commit()
        except sqlite3.Error as e:
            print(f"An error occurred during table creation: {e}")
            self.conn.rollback()
            
    def create_admin(self):
        try:
            with self.conn:
                # Check if admin already exists
                self.cursor.execute("SELECT * FROM users WHERE role = 'admin'")
                if not self.cursor.fetchone():
                    self.cursor.execute("""
                        INSERT INTO users (username, password, role)
                        VALUES (?, ?, ?)
                    """, ('Admin0001','Good@Time$', 'admin'))
                    self.conn.commit()
                else:
                    print("Admin user already exists.")
        except sqlite3.Error as e:
            print(f"Error creating admin user: {e}")
    def register(self, username, password):
            
            
            try:
                with self.conn:
                    self.cursor.execute(
                        "INSERT INTO users (username, password) VALUES (?, ?)", 
                        (username, password)
                    )
                    return self.cursor.lastrowid
            except sqlite3.Error as e:
                print(f"An error occurred during user registration: {e}")
                self.conn.rollback()
                return None

    def login(self, username, password):
        try:
            with self.conn:
                self.cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
                user_data = self.cursor.fetchone()
                if user_data:
                    stored_password = user_data[2]
                    if stored_password == password:
                        user = User(
                            id=user_data[0],
                            username=user_data[1],
                            password= user_data[2],
                            role=user_data[3]
                        )
                        return user
                    
                else:
                    return None
        except sqlite3.Error as e:
            print(f"An error occurred during login: {e}")
            return None


    def save_password(self, user, password_data):
        try:
            with self.conn:
                self.cursor.execute("""
                    INSERT INTO passwords (
                        password_type, app_username, app_password, website, website_url, 
                        application_name, game_name, game_developer, date_created, date_last_updated , user_id
                    ) 
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    password_data['password_type'], password_data['app_username'], 
                    password_data['app_password'], password_data.get('website'), 
                    password_data.get('website_url'), password_data.get('application_name'), 
                    password_data.get('game_name'), password_data.get('game_developer'), 
                    password_data['date_created'], password_data['date_last_updated'], user.id
                ))
        except sqlite3.Error as e:
            print(f"An error occurred while saving the password: {e}")

    

    def get_passwords(self, user_id):
        try:
            with self.conn:
                self.cursor.execute("SELECT * FROM passwords WHERE user_id = ?", (user_id,))
                passwords = self.cursor.fetchall()
                results=[]
                for pwd in passwords:
                    password_data = {
                        'Password ID'  : pwd[0],
                        'Password Type': pwd[1],
                        'App Username': pwd[2],
                        'App Password': pwd[3],  
                        'Website': pwd[4],
                        'Website URL': pwd[5],
                        'Application Name': pwd[6],
                        'Game Name': pwd[7],
                        'Game Developer': pwd[8],
                        'Date Created': pwd[9],
                        'Date Last Updated': pwd[10]
                    }
                    # Remove None values
                    password_data = {k: v for k, v in password_data.items() if v is not None}
                    results.append(password_data)
                return results
        except sqlite3.Error as e:
            print(f"An error occurred while fetching passwords: {e}")
            return []
    def edit_password(self, user, password_id, password_data):
        try:
            with self.conn:
                self.cursor.execute("""
                    UPDATE passwords 
                    SET password_type = ?, app_username = ?, app_password = ?, website = ?, website_url = ?, 
                    application_name = ?, game_name = ?, game_developer = ?, date_last_updated = ?
                    WHERE password_id = ? AND user_id = ?
                """, (
                    password_data['password_type'],
                    password_data['app_username'],
                    password_data['app_password'],
                    password_data.get('website', ''),
                    password_data.get('website_url', ''),
                    password_data.get('application_name', ''),
                    password_data.get('game_name', ''),
                    password_data.get('game_developer', ''),
                    password_data['date_last_updated'],
                    password_id,
                    user.id
                ))
                if self.cursor.rowcount == 0:
                    print("Password not found")
        except sqlite3.Error as e:
            self.conn.rollback()
            print(f"An error occurred: {e}")

    def delete_pwd(self,password_id):
        try:
            with self.conn:
                self.cursor.execute("""DELETE FROM passwords WHERE password_id = ?""", (password_id))
                if self.cursor.rowcount == 0:
                    print("No password found with the given ID for this user.")
                else:
                    print("Password deleted successfully.")
        except sqlite3.Error as e:
            self.conn.rollback()
            print(f"An error occurred while deleting the password: {e}")
    
    def sort_pwd_by_lastUpdated(self, user_id):
        try:
            with self.conn:
                self.cursor.execute("""
                    SELECT * FROM passwords 
                    WHERE user_id = ? 
                    ORDER BY date_last_updated DESC
                """, (user_id,))
                passwords = self.cursor.fetchall()
                result = []
                for pwd in passwords:
                    password_data = {
                        'Password ID': pwd[0],
                        'Password Type': pwd[1],
                        'App Username': pwd[2],
                        'App Password': pwd[3],
                        'Website': pwd[4],
                        'Website URL': pwd[5],
                        'Application Name': pwd[6],
                        'Game Name': pwd[7],
                        'Game Developer': pwd[8],
                        'Date Created': pwd[9],
                        'Date Last Updated': pwd[10]
                    }
                    # Remove None values
                    password_data = {k: v for k, v in password_data.items() if v is not None}
                    result.append(password_data)
                return result
        except sqlite3.Error as e:
            print(f"An error occurred while fetching sorted passwords: {e}")
            return []
    def search_passwords(self, user_id, search_term):
        try:
            with self.conn:
                self.cursor.execute("""
                    SELECT * FROM passwords 
                    WHERE user_id = ? AND (
                        website LIKE ? OR 
                        application_name LIKE ? OR 
                        game_name LIKE ?
                    )
                """, (user_id, f'%{search_term}%', f'%{search_term}%', f'%{search_term}%'))
                passwords = self.cursor.fetchall()
                results = []
                for pwd in passwords:
                    password_data = {
                        'Password ID': pwd[0],
                        'Password Type': pwd[1],
                        'App Username': pwd[2],
                        'App Password': pwd[3],
                        'Website': pwd[4],
                        'Website URL': pwd[5],
                        'Application Name': pwd[6],
                        'Game Name': pwd[7],
                        'Game Developer': pwd[8],
                        'Date Created': pwd[9],
                        'Date Last Updated': pwd[10]
                    }
                    # Remove None values
                    password_data = {k: v for k, v in password_data.items() if v is not None}
                    results.append(password_data)
                return results
        except sqlite3.Error as e:
            print(f"An error occurred while searching for passwords: {e}")
            return []
    
    def close(self):
        if self.conn:
            self.conn.close()
