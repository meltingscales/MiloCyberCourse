"""D1: the meeting rooms of an office, as a web app.

    /                 all the rooms, each with a link to its page
    /room?name=lab    one room
    /free?seats=10    the rooms with 10 seats or more

Start it in the folder trackD-webSecurity:  py web_lab.py D1 app      Then open http://localhost:8080
"""
from web_lab import Answer, Request, error

ROOMS = {"lab": 12, "attic": 4, "hall": 80, "library": 12}


def room_list(names: list[str]) -> str:
    """Give back a list in HTML, with a link for each name. For ["lab", "attic"]:

    <ul>
    <li><a href="/room?name=lab">lab</a></li>
    <li><a href="/room?name=attic">attic</a></li>
    </ul>
    """
    # FILLMEIN hint: start with the text "<ul>\n", and add a piece in a loop, like home() in demo.py
    raise NotImplementedError("FILLMEIN")


def home(request: Request) -> str:
    """The page /: the heading, and the list of all rooms.

    <h1>Meeting rooms</h1>
    <ul> ... </ul>
    """
    raise NotImplementedError("FILLMEIN")


def room(request: Request) -> str | Answer:
    """The page /room?name=lab

    <h1>lab</h1>
    <p>Seats: 12</p>

    If there's no such room, or no name in the address: error(404, "No such room")
    """
    raise NotImplementedError("FILLMEIN")


def free(request: Request) -> str | Answer:
    """The page /free?seats=10

    <h1>Rooms with 10 seats or more</h1>
    <ul> ... </ul>

    If no room is big enough, the page says <p>Nothing found</p> in place of the list.
    If seats is missing, or isn't a whole number: error(400, "seats must be a whole number")
    """
    # FILLMEIN hint: what does int() do with a text that isn't a number?
    raise NotImplementedError("FILLMEIN")


ROUTES = {
    "GET /": home,
    # FILLMEIN: the other two pages are missing here
}
