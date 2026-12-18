"""Split a restaurant bill between friends, optionally with one lucky friend."""

import random


def split_bill(bill: float, names: list[str], lucky: str | None = None) -> dict[str, float]:
    """Return how much each friend pays.

    Without a lucky friend everybody pays an equal rounded share. A lucky friend
    pays nothing and the bill is divided between the rest. If the only friend is
    lucky, nobody has to pay.
    """
    names = list(dict.fromkeys(names))
    if not names:
        return {}
    if lucky is None:
        share = round(bill / len(names), 2)
        return {name: share for name in names}
    if len(names) == 1:
        return {names[0]: 0}
    share = round(bill / (len(names) - 1), 2)
    return {name: (0 if name == lucky else share) for name in names}


def main() -> None:
    print("Enter the number of friends joining (including you):")
    number = int(input())
    print()
    if number <= 0:
        print("No one is joining for the party")
        return

    print("Enter the name of every friend (including you), each on a new line:")
    names = [input() for _ in range(number)]
    print()

    print("Enter the total bill value:")
    bill = float(input())
    print()

    answer = input('Do you want to use the "Who is lucky?" feature? Write Yes/No:\n')
    print()

    lucky = None
    if answer == "Yes":
        lucky = random.choice(names)
        print(f"{lucky} is the lucky one!")
    else:
        print("No one is going to be lucky")
    print()

    print(split_bill(bill, names, lucky))


if __name__ == "__main__":
    main()
