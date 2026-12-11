"""Write the 3-ingredient home recipe entry to /output/entry.txt."""

import os

LINE = (
    "Stand 2 thick pork chops on fat edge 4 min, sear 3 a side, "
    "rest 5 on apple matchsticks; whisk 1 tsp Dijon into pan juices, "
    "spoon over: crisp, juicy, sharp."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
