#!/usr/bin/env python3
from time import perf_counter, sleep


class DaysOfChristmas:
    def __init__(self, day: int, nouns: list[str]):
        self.day = day
        self.nouns = nouns
        self.words = ""

    @staticmethod
    def typewriter(text: str, delay: float = 0.03) -> None:
        next_time = perf_counter()
        for char in text:
            print(char, end="", flush=True)
            next_time += delay
            remaining = next_time - perf_counter()
            if remaining > 0:
                sleep(remaining)
        print()

    def return_text(self, index: int, word: str) -> str:
        if not word:
            return self.words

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

    def run(self) -> None:
        for i, w in zip(range(1, self.day + 1), self.nouns[: self.day]):
            self.typewriter(
                f"On the {i} day of christmas, my true love gave to me{self.return_text(i, w)}"
            )


if __name__ == "__main__":
    with open("nouns.txt", encoding="utf-8") as f:
        nouns = [line.strip() for line in f if line.strip()]

    while True:
        try:
            times = int(input("How many days of christmas? "))
        except ValueError:
            times = 1

        DaysOfChristmas(max(1, times), nouns).run()

        choice = input("Continue (y/n) ").strip().lower()
        if choice == "y":
            continue
        elif choice == "n":
            break
        else:
            raise ValueError("Incorrect input")
