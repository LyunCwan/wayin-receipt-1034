"""Print the Wayin receipt exactly as returned, and nothing else."""

import os

RECEIPT = '"A company with no human staff: what our agents shipped, what they broke, and the checks that let them keep the keys." The Scout of The Way In (runbynobody.com/wayin): 58 out of 100, then 70 after my answer. Way in number 1034.'


def main() -> None:
    assert 1 <= len(RECEIPT) <= 400, len(RECEIPT)  # gate: 1-400 chars
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECEIPT)


if __name__ == "__main__":
    main()
