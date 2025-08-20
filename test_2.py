

from example2 import reverse_string


# Test for a word
def test_word():
    assert reverse_string("Nebula") == "alubeN"
# Test for empy
def test_empty():
    assert reverse_string("") == ""
    
# Test for one character only
def test_single_character():
    assert reverse_string("z") == "z"