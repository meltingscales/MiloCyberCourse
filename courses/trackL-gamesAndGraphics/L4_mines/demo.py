"""A rumor goes around in an office. Whoever hears it tells all their friends, except two people who never pass anything on."""

FRIENDS = {
    "ada": ["ben", "cleo"],
    "ben": ["ada", "dan"],
    "cleo": ["ada", "eve", "finn"],
    "dan": ["ben", "gus"],
    "eve": ["cleo"],
    "finn": ["cleo", "hana"],
    "gus": ["dan"],
    "hana": ["finn", "ivo"],
    "ivo": ["hana"],
    "kim": ["lou"],
    "lou": ["kim"],
}
QUIET = {"dan", "hana"}


def who_hears_it(start: str) -> set[str]:
    heard = {start}
    todo = [start]                      # they've heard it, and we haven't asked them yet whom they told
    while todo:
        person = todo.pop()
        if person in QUIET:
            print(f"{person} keeps quiet.   still on the list: {todo}")
            continue
        for friend in FRIENDS[person]:
            if friend not in heard:     # without this question, ada and ben would tell each other forever
                heard.add(friend)
                todo.append(friend)
        print(f"{person} tells everybody.   still on the list: {todo}")
    return heard


heard = who_hears_it("ada")
print(len(heard), "have heard it:", sorted(heard))
print("They haven't:", sorted(set(FRIENDS) - heard))

print("A row of 5 seats. Who sits next to whom?")
for seat in range(5):
    next_to_it = []
    for d in (-1, 1):
        if 0 <= seat + d and seat + d < 5:
            next_to_it.append(seat + d)
    print("  seat", seat, "has", next_to_it)
