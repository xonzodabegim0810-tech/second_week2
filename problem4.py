class UserAccount:
    def __init__(self, username, email, password):
        self._username = username
        self.email = email
        self.__password = password
    @property 
    def username(self):
        return self._username 
    @property 
    def email(self):
        return self._email
    @email.setter
    def email(self, new_email: str):
        if new_email.count("@") != 1:
            raise ValueError("Invalid email address")
        self._email = new_email
        
    