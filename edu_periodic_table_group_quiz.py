"""Periodic Table Group Quiz - elements, groups, periods and trends."""
import random
from dataclasses import dataclass


@dataclass(frozen=True)
class Element:
    number: int
    symbol: str
    name: str
    group: int      # 1-18, 0 for f-block entries here
    period: int
    category: str


ELEMENTS = [
    Element(1, "H", "Hydrogen", 1, 1, "nonmetal"),
    Element(2, "He", "Helium", 18, 1, "noble gas"),
    Element(3, "Li", "Lithium", 1, 2, "alkali metal"),
    Element(4, "Be", "Beryllium", 2, 2, "alkaline earth"),
    Element(5, "B", "Boron", 13, 2, "metalloid"),
    Element(6, "C", "Carbon", 14, 2, "nonmetal"),
    Element(7, "N", "Nitrogen", 15, 2, "nonmetal"),
    Element(8, "O", "Oxygen", 16, 2, "nonmetal"),
    Element(9, "F", "Fluorine", 17, 2, "halogen"),
    Element(10, "Ne", "Neon", 18, 2, "noble gas"),
    Element(11, "Na", "Sodium", 1, 3, "alkali metal"),
    Element(12, "Mg", "Magnesium", 2, 3, "alkaline earth"),
    Element(13, "Al", "Aluminium", 13, 3, "post-transition metal"),
    Element(14, "Si", "Silicon", 14, 3, "metalloid"),
    Element(15, "P", "Phosphorus", 15, 3, "nonmetal"),
    Element(16, "S", "Sulfur", 16, 3, "nonmetal"),
    Element(17, "Cl", "Chlorine", 17, 3, "halogen"),
    Element(18, "Ar", "Argon", 18, 3, "noble gas"),
    Element(19, "K", "Potassium", 1, 4, "alkali metal"),
    Element(20, "Ca", "Calcium", 2, 4, "alkaline earth"),
    Element(26, "Fe", "Iron", 8, 4, "transition metal"),
    Element(29, "Cu", "Copper", 11, 4, "transition metal"),
    Element(30, "Zn", "Zinc", 12, 4, "transition metal"),
    Element(35, "Br", "Bromine", 17, 4, "halogen"),
    Element(36, "Kr", "Krypton", 18, 4, "noble gas"),
    Element(47, "Ag", "Silver", 11, 5, "transition metal"),
    Element(53, "I", "Iodine", 17, 5, "halogen"),
    Element(54, "Xe", "Xenon", 18, 5, "noble gas"),
    Element(79, "Au", "Gold", 11, 6, "transition metal"),
    Element(82, "Pb", "Lead", 14, 6, "post-transition metal"),
]
GROUP_NAMES = {1: "alkali metals", 2: "alkaline earth metals", 17: "halogens",
               18: "noble gases"}


def by_symbol(symbol):
    for element in ELEMENTS:
        if element.symbol.lower() == symbol.lower():
            return element
    raise KeyError(symbol)


def in_group(group):
    return [e for e in ELEMENTS if e.group == group]


def in_period(period):
    return [e for e in ELEMENTS if e.period == period]


def valence_electrons(element):
    """Main-group shortcut: group number for 1-2, group-10 for 13-18."""
    if element.group in (1, 2):
        return element.group
    if 13 <= element.group <= 18:
        return element.group - 10
    return None  # transition metals vary


def ion_charge_guess(element):
    """Common ion charge for main-group elements, else None."""
    valence = valence_electrons(element)
    if valence is None or element.group == 18:
        return 0 if element.group == 18 else None
    return valence if valence <= 4 else valence - 8


def make_quiz(count=8, seed=3):
    rng = random.Random(seed)
    quiz = []
    for element in rng.sample(ELEMENTS, count):
        kind = rng.choice(["group", "symbol", "category", "period"])
        if kind == "group":
            quiz.append((f"Which group is {element.name} ({element.symbol}) in?",
                         str(element.group)))
        elif kind == "symbol":
            quiz.append((f"What is the symbol for {element.name}?", element.symbol))
        elif kind == "category":
            quiz.append((f"What category is {element.name}?", element.category))
        else:
            quiz.append((f"Which period is {element.name} in?", str(element.period)))
    return quiz


def grade(quiz, answers):
    results = [(q, given, expected,
                given.strip().lower() == expected.lower())
               for (q, expected), given in zip(quiz, answers)]
    return sum(1 for *_, ok in results if ok), results


def group_summary(group):
    members = in_group(group)
    name = GROUP_NAMES.get(group, f"group {group}")
    listing = ", ".join(f"{e.name} ({e.symbol})" for e in members)
    return f"Group {group} - {name}: {listing}"


def demo():
    for group in [1, 2, 17, 18]:
        print(group_summary(group))
    print("\nPeriod 3:", ", ".join(e.symbol for e in in_period(3)))
    print("\nValence and likely ion charge:")
    for symbol in ["Na", "Mg", "Al", "Cl", "O", "Ne", "Fe"]:
        element = by_symbol(symbol)
        print(f"  {element.name:<10} group {element.group:>2} "
              f"valence={valence_electrons(element)} ion={ion_charge_guess(element)}")
    quiz = make_quiz(count=8, seed=5)
    simulated = [answer if i != 1 else "?" for i, (_, answer) in enumerate(quiz)]
    score, results = grade(quiz, simulated)
    print("\nSample quiz (simulated learner, one deliberate miss):")
    for question, given, expected, ok in results:
        print(f"  {'OK ' if ok else 'MISS'} {question} gave {given}, answer {expected}")
    print(f"Score: {score}/{len(quiz)}")


if __name__ == "__main__":
    demo()
