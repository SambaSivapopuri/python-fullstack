class InsufficientBalance(Exception):
    """Raised when a withdrawal is larger than the balance."""


def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientBalance(f"Balance {balance}, requested {amount}")
    return balance - amount


for amount in [200, 900, "abc"]:
    try:
        left = withdraw(500, int(amount))
    except ValueError:
        print(f"{amount!r} is not a number")
    except InsufficientBalance as error:
        print("Declined:", error)
    else:
        print("Remaining:", left)
    finally:
        print("Transaction finished")
