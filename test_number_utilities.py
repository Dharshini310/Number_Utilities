from number_utilities import evenornot,square,max_of_two

def test_even():
    assert evenornot(2) == True

def test_square():
    assert square(3) == 9

def test_max_of_two():
    assert max_of_two(3,6) == 6