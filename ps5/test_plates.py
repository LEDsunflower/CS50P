from plates import is_valid

def test_length():
    assert is_valid("A") == False
    assert is_valid("ABCDEFG") == False
    assert is_valid("AB") == True


def test_beginning_letters():
    assert is_valid("11") == False
    assert is_valid("1A") == False
    assert is_valid("A1") == False

def test_numbers():
    assert is_valid("CS50") == True
    assert is_valid("CS05") == False
    assert is_valid("AAA222") == True
    assert is_valid("AAA22A") == False


def test_punctuation():
    assert is_valid("PI3.14") == False
    assert is_valid("HEL LO") == False
    assert is_valid("CS50!") == False
