import os

# Kitchen perfumery entry: a 30.0g small-batch recipe inspired by the
# public notes of Black Opium (coffee, vanilla, white flowers, patchouli).
# The text below is written verbatim to entry.txt; keep it byte-identical.
ENTRY = """Midnight Coffee (inspired by Black Opium's public notes, not its formula)
Makes 30.0g (~35ml eau de parfum); weigh on a 0.1g scale:
Perfumer's alcohol (96% ethanol) 24.9g
Vanilla absolute 1.3g; black coffee absolute 1.1g
Jasmine absolute 0.6g; orange blossom absolute 0.5g
Patchouli essential oil 0.5g; cedarwood essential oil 0.5g
Pear accord (fragrance grade) 0.4g; pink pepper essential oil 0.2g
Total 30.0g; scent materials 5.1g (17%).
1. In a clean, dry glass bottle weigh patchouli, cedar, vanilla, coffee. Warm thick absolutes in warm water to pour; never over flame.
2. Add jasmine, orange blossom, pear, pink pepper; swirl.
3. Add alcohol slowly, cap, shake 30 seconds, label date/ingredients.
4. Macerate cool/dark 2 weeks, shaking daily week one; cure 2 more weeks (4 total) before wearing. Filter only if cloudy.
Safety: flammable-keep from flame, eyes, children. Follow suppliers' IFRA skin limits. Patch-test inside elbow, wait 24-48h, skip if red/itchy; avoid broken skin."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
