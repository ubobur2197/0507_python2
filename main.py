class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.login_count = 0

    def login(self, username, password):
        if username == self.username and password == self.password:
            self.login_count += 1
            print(f"Xush kelibsiz, {self.username}. Siz {self.login_count} marta tizimga kirdingiz.")
            return True
        else:
            print("Login yoki parol xato.")
            return False

    def get_login_count(self):
        return self.login_count

class UserManager:
    def __init__(self):
        self.users = {}

    def add_user(self, username, password):
        if username not in self.users:
            self.users[username] = User(username, password)
            print(f"Foydalanuvchi {username} muvaffaqiyatli qo'shildi.")
        else:
            print(f"Foydalanuvchi {username} allaqachon mavjud.")

    def get_user(self, username):
        return self.users.get(username)

def main():
    user_manager = UserManager()

    while True:
        print("\n1. Ro'yxatdan o'tish")
        print("2. Tizimga kirish")
        print("3. Chiqish")
        choice = input("Tanlang: ")

        if choice == "1":
            username = input("Username: ")
            password = input("Password: ")
            user_manager.add_user(username, password)
        elif choice == "2":
            username = input("Username: ")
            password = input("Password: ")
            user = user_manager.get_user(username)
            if user:
                user.login(username, password)
            else:
                print("Foydalanuvchi topilmadi.")
        elif choice == "3":
            break
        else:
            print("Noto'g'ri tanlov.")

if __name__ == "__main__":
    main()