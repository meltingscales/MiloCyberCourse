"""3c part 3: command injection against lookup.c.

lookup.c runs:   grep -i '<whatever you type>' phonebook.txt
in a shell. There's a file named secret.txt in the same folder. Make the program print it.

Hints: a ' ends the quoted string. ; starts a new shell command. # starts a comment.
Try your ideas in a terminal first: run the grep line yourself with your input pasted in.
The grader puts a random flag in secret.txt, so you can't just guess its contents.

    echo "my secret" > secret.txt
    python3 injection.py | ./lookup
"""


def injection() -> str:
    """Return the line to type into lookup (without a trailing newline)."""
    # FILLMEIN
    raise NotImplementedError("FILLMEIN")


if __name__ == "__main__":
    print(injection())
