import pytest
from metrics import jaro, jaro_winkler, levenshtein, levenshtein_ratio, soundex

def test_levenshtein_basics():
    assert levenshtein("kitten", "sitting") == 3
    assert levenshtein("", "abc") == 3
    assert levenshtein("same", "same") == 0
    assert levenshtein("flaw", "lawn") == 2

def test_levenshtein_symmetric():
    assert levenshtein("abc", "yabd") == levenshtein("yabd", "abc")

def test_ratio():
    assert levenshtein_ratio("abc", "abc") == 1.0
    assert levenshtein_ratio("", "") == 1.0
    assert 0 <= levenshtein_ratio("abc", "xyz") < 1

def test_jaro_known_values():
    assert jaro("MARTHA", "MARHTA") == pytest.approx(0.944, abs=1e-3)
    assert jaro("DIXON", "DICKSONX") == pytest.approx(0.767, abs=1e-3)
    assert jaro("", "") == 1.0
    assert jaro("abc", "") == 0.0

def test_jaro_winkler_prefix_boost():
    assert jaro_winkler("MARTHA", "MARHTA") > jaro("MARTHA", "MARHTA")
    assert jaro_winkler("abc", "xyz") == jaro("abc", "xyz") == 0.0

def test_jw_bounds():
    assert 0 <= jaro_winkler("DwAyNE", "DuANE") <= 1

def test_soundex_known():
    assert soundex("Robert") == "R163"
    assert soundex("Rupert") == "R163"
    assert soundex("Ashcraft") == "A261"
    assert soundex("") == ""

def test_soundex_first_letter_kept():
    assert soundex("Euler")[0] == "E"
