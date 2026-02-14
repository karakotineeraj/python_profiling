from typing import Iterable

from line_profiler import profile

@profile
def main():
    listPart: list[int] = []

    for i in range(1, 10000000):
        listPart.append(i)

    listComp: Iterable[int] = (x for x in range(1, 10_000_000))

if __name__ == "__main__":
    main()
