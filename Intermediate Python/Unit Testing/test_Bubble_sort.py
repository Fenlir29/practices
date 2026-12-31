import pytest
import random
from Bubble_sort import bubble_sort

def test_small_list():
    input_list = [10, 2, 5, 6, 9, 1, 8]
    expected_out = [1, 2, 5, 6, 8, 9, 10]

    bubble_sort(input_list)

    assert input_list == expected_out

def test_large_list():
    input_list = [random.randint(0, 1000) for _ in range(150)]
    expected_out = sorted(input_list.copy())

    bubble_sort(input_list)

    assert input_list == expected_out
        

def test_empty_list():
    input_list = []

    bubble_sort(input_list)

    assert input_list == []

def test_invalid_parameters():
    invalid_input = 1
    with pytest.raises(TypeError):
        bubble_sort(invalid_input)