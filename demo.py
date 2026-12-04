from metrics import jaro, jaro_winkler, levenshtein, levenshtein_ratio, soundex

pairs = [("kitten", "sitting"), ("Ahmed", "Ahmad"), ("Ashcraft", "Ashcroft"), ("data", "date"), ("apple", "orange")]
print(f"{'a':>10} {'b':>10} {'lev':>5} {'lev_r':>7} {'jaro':>7} {'jw':>7}")
for a, b in pairs:
    print(f"{a:>10} {b:>10} {levenshtein(a,b):>5} {levenshtein_ratio(a,b):>7.3f} {jaro(a,b):>7.3f} {jaro_winkler(a,b):>7.3f}")

names = ["Ahmed Abdelaziz", "Ahmad Abd elaziz", "Ahmed Abdelaaziz", "Mohamed Samy", "Aly Hassan", "Ali Hasan"]
print("\nfuzzy duplicate detection (jw >= 0.88):")
seen = []
for n in names:
    dup = next((s for s in seen if jaro_winkler(n.lower(), s.lower()) >= 0.88), None)
    print(f"  {n:<20} -> {'DUPLICATE of ' + repr(dup) if dup else 'new'}")
    if not dup:
        seen.append(n)
print("\nsoundex:", [(n, soundex(n)) for n in ("Ashcraft", "Ashcroft", "Robert", "Rupert")])
