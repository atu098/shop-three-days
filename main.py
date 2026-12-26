# shop-three-days: a guest book kept at one small counter for three days.
# The shop is named first, with what it sells, before any day begins.
# Nora drove a night bus for thirty years and writes in a blue notebook.
# Day one must make a plain promise that later days can actually keep.
# The promise is a window seat and honey tea at the same small price.
# Her cold hands after the shift are the one detail worth remembering.
# Day two lets her remember the price wrong, as tired people honestly do.
# The shop corrects her kindly and points to what was written down.
# She then asks for an unfair favour: every last pair kept for her alone.
# The shop says no to that, because other cold hands also come in.
# Instead it offers to mend her own gloves while her tea is poured.
# That refusal keeps faith with strangers she will never meet.
# Day three pays the promise off exactly, seat and tea and price unchanged.
# Her blue notebook helps here: the shop asks her to check her own page.
# Nothing is invented about her life beyond what she herself has said.
# Stamps chain LANTERN to NIGHT to TEAPOT, last letter to first.
# Each day keeps her words, the answer, and what she thought of it.
# Short and warm beats long: no boasting, no link, no filler.
import os

ENTRY = """The Last Stop, selling strong tea, mended gloves and plain notebooks.

Day 1 [LANTERN]
Nora: "Thirty years on the night bus. My hands are still cold after a shift. Is the honey tea strong, and what does it cost?"
Shop: "Strong, and two coins. Tomorrow the window seat and a cup will be kept for you at the same price."
Nora thought: "Written in my blue notebook. We shall see."

Day 2 [NIGHT]
Nora: "You said one coin yesterday. And keep every last pair of gloves for me, so nobody else takes them."
Shop: "Kindly, Nora, it was two coins; your notebook will show it. I cannot keep all the gloves from other cold hands, but I will mend yours free while your tea pours."
Nora thought: "Checked the page. Two coins. Fair, and my gloves came back warm."

Day 3 [TEAPOT]
Nora: "Is my seat kept, or did the promise melt?"
Shop: "Kept, by the window, honey tea strong, two coins, as promised. Sit and warm those driver's hands."
Nora thought: "Same seat, same price, same word. I will come back."
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
