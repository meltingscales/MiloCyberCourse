"""D7, part 2: repair the bank.

    1. Deleting a contact becomes a POST request too: a small form with a button in place of the link, and   POST /contact/delete
       in ROUTES in place of   GET /contact/delete. The name now comes from request["form"].
    2. Every form that changes something (transfer, delete) has a hidden field   token   . Its value is a random text that belongs
       to the visitor's session: home() makes it once, and keeps it in request["session"].
       transfer() and delete_contact() check it, right after "Log in first". If it's missing or wrong:
       error(403, "This form didn't come from our page")
    3. The cookie of the login says SameSite=Lax. (HttpOnly stays. Leave out Secure, or keep it.)

Try it:  py web_lab.py D7 fixed --show      And your trap on it:  py web_lab.py D7 attack fixed
"""
import secrets

from web_lab import Answer, Request, error, log_in, log_out, redirect

PASSWORDS = {"kim": "tulip-7", "mallory": "red-herring-3"}
MONEY = {"kim": 500, "ada": 300, "mallory": 20}
CONTACTS = {"kim": ["ada", "ben"], "mallory": []}


def right_token(request: Request) -> bool:
    """Give back True if the form has the token of this visitor's session. If one of the two is missing, give back False."""
    raise NotImplementedError("FILLMEIN")


def home(request: Request) -> str:
    name = request["session"].get("user")
    if name is None:
        return """<h1>Bank</h1>
<form method="post" action="/login">
<p>Name: <input name="name"> Password: <input name="password" type="password"> <button>Log in</button></p>
</form>
"""
    # FILLMEIN: if the session has no token yet, make one. Then put it into the forms below
    page = f"""<h1>Bank: {name}</h1>
<p>You have {MONEY[name]} euros</p>
<form method="post" action="/transfer">
<p>Send <input name="amount" size="5"> euros to <input name="to"> <button>Send</button></p>
</form>
<h2>Contacts</h2>
<ul>
"""
    for contact in CONTACTS[name]:
        page += f'<li>{contact} <a href="/contact/delete?name={contact}">delete</a></li>\n'
    return page + '</ul>\n<form method="post" action="/logout"><button>Log out</button></form>\n'


def login(request: Request) -> Answer:
    name = request["form"].get("name", "")
    if name not in PASSWORDS or PASSWORDS[name] != request["form"].get("password", ""):
        return error(401, "Wrong name or password")
    # FILLMEIN: SameSite
    return log_in(name, cookie="bank", flags="HttpOnly; SameSite=None; Secure")


def transfer(request: Request) -> Answer:
    name = request["session"].get("user")
    if name is None:
        return error(401, "Log in first")
    # FILLMEIN: check the token
    to, amount = request["form"].get("to", ""), request["form"].get("amount", "")
    if to not in MONEY or not amount.isdecimal() or not 0 < int(amount) <= MONEY[name]:
        return error(400, "That doesn't work. Check the name and the amount")
    MONEY[name] -= int(amount)
    MONEY[to] += int(amount)
    return redirect("/")


def delete_contact(request: Request) -> Answer:
    name = request["session"].get("user")
    if name is None:
        return error(401, "Log in first")
    # FILLMEIN: check the token, and take the name from the form
    contact = request["query"].get("name", "")
    if contact not in CONTACTS[name]:
        return error(404, "No such contact")
    CONTACTS[name].remove(contact)
    return redirect("/")


ROUTES = {
    "GET /": home,
    "POST /login": login,
    "POST /logout": log_out,
    "POST /transfer": transfer,
    # FILLMEIN: POST
    "GET /contact/delete": delete_contact,
}
