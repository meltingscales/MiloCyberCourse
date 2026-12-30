"""Money goes from one account to another: once clumsy, once all or nothing. And a function that gets another function."""
from collections.abc import Callable

Accounts = list[list]       # each account is a list [name, euros]


def find(accounts: Accounts, name: str) -> int | None:
    """The number of the account with this name, or None."""
    for number, account in enumerate(accounts):
        if account[0] == name:
            return number
    return None


def send(accounts: Accounts, giver: str, taker: str, euros: int) -> bool:
    """Takes the money first, and only then looks for the other account. False if something went wrong."""
    accounts[find(accounts, giver)][1] -= euros
    number = find(accounts, taker)
    if number is None:
        return False
    accounts[number][1] += euros
    return True


def send_safely(accounts: Accounts, giver: str, taker: str, euros: int) -> Accounts | None:
    """The same work on a copy. Gives back the new accounts, or None."""
    new = []
    for account in accounts:
        new.append(list(account))
    if send(new, giver, taker, euros):
        return new
    return None


def names_with(accounts: Accounts, test: Callable[[int], bool]) -> list[str]:
    """The names of all accounts where test(euros) says True."""
    found = []
    for name, euros in accounts:
        if test(euros):
            found.append(name)
    return found


def is_empty(euros: int) -> bool:
    return euros == 0


def is_rich(euros: int) -> bool:
    return euros >= 50


def total(accounts: Accounts) -> int:
    result = 0
    for _, euros in accounts:       # _ is a name for something that you don't need
        result += euros
    return result


accounts = [["ada", 60], ["ben", 0], ["kim", 15]]
print("At the start:   ", accounts, " together", total(accounts))
print("empty:", names_with(accounts, is_empty), "  rich:", names_with(accounts, is_rich))

print("Clumsy, to 'bne':", send(accounts, "ada", "bne", 20))
print("Afterwards:     ", accounts, " together", total(accounts))

accounts = [["ada", 60], ["ben", 0], ["kim", 15]]
print("Safely, to 'bne':", send_safely(accounts, "ada", "bne", 20))
print("Afterwards:     ", accounts, " together", total(accounts))

new = send_safely(accounts, "ada", "ben", 20)
if new is not None:
    accounts = new
print("Safely, to 'ben':", accounts, " together", total(accounts))
