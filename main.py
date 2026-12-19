class DaysOfChristmas:
    def __init__(self, day: int, nouns: list[str]):
        self.day = day
        self.nouns = nouns
        self.words = ""

    def return_text(self, index: int, word: str) -> str:
        gift = ""

        if index == 1:
            gift = f" a {word}"
        elif index <= 5:
            gift = f" {index} {word}"
        else:
            match word[-1]:
                case "y":
                    gift = f" {index} {word[:-1]}ies {word}ing"
                case "s":
                    gift = f" {index} {word} {word}ing"
                case "e":
                    gift = f" {index} {word}s {word[:-1]}ing"
                case _:
                    gift = f" {index} {word}s {word}ing"

        if index == 2:
            self.words = gift + " and" + self.words
        else:
            self.words = gift + self.words
        return self.words

    def run(self):
        for i, w in zip(range(1, self.day + 1), self.nouns[: self.day]):
            print(f"On the {i} day of christmas, my true love gave to me{self.return_text(i, w)}")

if __name__ == "__main__":
    with open("nouns.txt") as f:
        nouns = f.read().splitlines()
    try:
        times = int(input("How many days of christmas? "))
    except ValueError:
        times = 1

    DaysOfChristmas(times, nouns).run()
