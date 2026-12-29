"""D5, part 1: three SQL injections on the help desk in vulnerable.py. Only this practice app, on your own computer.

Try them:  py web_lab.py D5 attack      You also see the SQL that the app makes out of your text.
"""
from web_lab import Browser

# 1. Log in as admin. You don't know the password, so the app always gets the wrong one: xxx
LOGIN_NAME = "FILLMEIN"

# 2. Search for this, and the list also shows the titles that aren't public
SEARCH = "FILLMEIN"

# 3. Read the text of article 4, which isn't public
ARTICLE_ID = "FILLMEIN"


def run(browser: Browser) -> None:
    print(browser.get("/search", text=SEARCH)["text"])
    print(browser.get("/article", id=ARTICLE_ID)["text"])
    print(browser.post("/login", name=LOGIN_NAME, password="xxx")["text"])
