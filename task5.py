#Login system

class Login_sys:
    __password = "python@1234"
    __attempt = 3
    
    def __init__(self):
        self.__password = "python@123"   # private variable

    def login(self):
        attempts = 3

        while attempts > 0:
            try:
                user_password = input("Enter Password: ")

                if user_password == self.__password:
                    print("Login Successful!")
                    return

                else:
                    attempts -= 1
                    print(f"Wrong Password! Attempts left: {attempts}")

            except Exception as e:
                print("Error:", e)

            finally:
                print("Login attempt completed.\n")

        print("Account Locked! Too many wrong attempts.")


# Object Creation
user = LoginSystem()
user.login()