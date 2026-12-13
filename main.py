import os

# Fridge-light entry: one witness, one handful of shredded cheese,
# one negotiated silence. The price of that silence is cake,
# payable immediately, in the dark, standing up.
# Revision: shredded cheese by the handful is the crime.
# The light has seen worse and kept every secret.
# Cake is simply the retainer for continued silence.
LINE = (
    "The fridge light saw me at 3 a.m. eating shredded cheese by "
    "the handful and has agreed, for one more slice of cake, "
    "to say nothing."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
