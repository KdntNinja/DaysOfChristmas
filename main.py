times = int(input("Enter times: "))
with open("nouns.txt") as f:
    nouns = f.read().splitlines()
for i, w in zip(range(times, 0, -1), reversed(nouns[:times])):
    if i <= 12:
        print(w)
    else:
        match w[-1]:
            case "y": print(f"On the {i} day of christmas, my true love gave to me {i} {w[:-1]}ies {w}ing")
            case "s": print(f"On the {i} day of christmas, my true love gave to me {i} {w} {w}ing")
            case "e": print(f"On the {i} day of christmas, my true love gave to me {i} {w}s {w[:-1]}ing")
            case _: print(f"On the {i} day of christmas, my true love gave to me {i} {w}s {w}ing")
