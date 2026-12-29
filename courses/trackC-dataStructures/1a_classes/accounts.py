"""C1a: your own kinds of objects: accounts that lock themselves.

An Account remembers its name and its wrong passwords. After too many wrong ones in a row, it locks.
An AccountList holds many accounts.

    ada = Account("ada")        # 3 wrong passwords are allowed, unless you say something else
    ada.wrong_password()
    print(ada.failed)           # 1
    print(ada.locked)           # False

Write the methods, and delete the lines with FILLMEIN as you go.
Try it:  py accounts.py
"""


class Account:
    """One user account. Its four values: name, limit, failed (wrong passwords in a row) and locked (True or False)."""

    def __init__(self, name, limit=3):
        """A new account has no wrong passwords, and it isn't locked."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def wrong_password(self):
        """Count one wrong password. When failed reaches the limit, lock the account.
        A locked account stays as it is: nothing is counted any more."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def right_password(self):
        """Not locked: start counting from 0 again, and return True. Locked: change nothing, and return False."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def unlock(self):
        """The help desk opens the account again: not locked, and no wrong passwords."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")


class AccountList:
    """Many accounts, in the order in which they were added."""

    def __init__(self):
        # FILLMEIN hint: a normal Python list is fine here, one for each AccountList
        raise NotImplementedError("FILLMEIN")

    def add(self, account):
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def __len__(self):
        """How many accounts? This makes len(...) work."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def find(self, name):
        """Return the Account with this name (the object itself), or None if there is none."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")

    def locked_names(self):
        """Return a list with the names of all locked accounts, in the order in which they were added."""
        # FILLMEIN
        raise NotImplementedError("FILLMEIN")


if __name__ == "__main__":
    team = AccountList()
    for name in ["ada", "ben", "cleo"]:
        team.add(Account(name))
    ben = team.find("ben")
    for _ in range(3):
        ben.wrong_password()
    print(len(team), "accounts, locked:", team.locked_names())   # 3 accounts, locked: ['ben']
    print("ben's right password:", ben.right_password())         # False: the account is locked
    ben.unlock()
    print("and after unlock:", ben.right_password())             # True
