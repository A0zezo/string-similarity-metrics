# string-similarity-metrics

Classic string metrics from scratch with no dependencies: Levenshtein distance and ratio, Jaro, Jaro-Winkler, and Soundex, applied to fuzzy duplicate detection on names.

## Real output (python demo.py)

```
         a          b   lev   lev_r    jaro      jw
    kitten    sitting     3   0.571   0.746   0.746
     Ahmed      Ahmad     1   0.800   0.867   0.907
  Ashcraft   Ashcroft     1   0.875   0.917   0.950
      data       date     1   0.750   0.833   0.883
     apple     orange     5   0.167   0.578   0.578

fuzzy duplicate detection (jw >= 0.88):
  Ahmed Abdelaziz      -> new
  Ahmad Abd elaziz     -> DUPLICATE of 'Ahmed Abdelaziz'
  Ahmed Abdelaaziz     -> DUPLICATE of 'Ahmed Abdelaziz'
  Mohamed Samy         -> new
  Aly Hassan           -> new
  Ali Hasan            -> DUPLICATE of 'Aly Hassan'

soundex: [('Ashcraft', 'A261'), ('Ashcroft', 'A261'), ('Robert', 'R163'), ('Rupert', 'R163')]
```

Tests pin the textbook reference values: jaro("MARTHA","MARHTA") = 0.944, soundex("Robert") = soundex("Rupert") = "R163".

## Honest limits

- Jaro-Winkler suits short names; for long strings or word reordering use token-based metrics.
- Soundex is English-phonetic circa 1918. Arabic or non-Latin names need transliteration first (the demo's "Ahmad"/"Ahmed" pair works because both are Latinized).
- A fixed 0.88 threshold on jaro-winkler will both miss real duplicates and catch false ones; tune per dataset.

## Run

```
pip install -r requirements.txt
python demo.py
python -m pytest -q   # 8 tests
```
