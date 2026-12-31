from all_functions import (
    total_list,
    backwards,
    printMm,
    sort_bya,
    prime_num,
    prim
)

def test_total_list_positive_numbers():
    assert total_list([1, 2, 3, 4, 5]) == 15

def test_total_list_negative_numbers():
    assert total_list([-1, -2, -3]) == -6

def test_total_list_mixed_numbers():
    assert total_list([10, -5, 3, -2]) == 6




def test_backwards_single_word():
    assert backwards("hola") == "aloh"

def test_backwards_word():
    assert backwards("hola mundo") == "odnum aloh"

def test_backwards_single_character():
    assert backwards("a") == "a"




def test_printMm_upper_and_lower(capsys):
    printMm("HolaMundo")
    captured = capsys.readouterr()
    assert captured.out == "Mayusculas:2 minusculas:7\n"

def test_printMm_only_uppercase(capsys):
    printMm("ABC")
    captured = capsys.readouterr()
    assert captured.out == "Mayusculas:3 minusculas:0\n"

def test_printMm_only_lowercase(capsys):
    printMm("abc")
    captured = capsys.readouterr()
    assert captured.out == "Mayusculas:0 minusculas:3\n"



def test_sort_bya_sort_words():
    assert sort_bya("perro-gato-raton") == "gato-perro-raton"

def test_sort_bya_single_word():
    assert sort_bya("hola") == "hola"

def test_sort_bya_words_with_uppercase():
    assert sort_bya("Zebra-Apple-Mango") == "Apple-Mango-Zebra"




def test_prime_num_is_prime():
    assert prime_num(7) is True

def test_prime_num_is_not_prime():
    assert prime_num(10) is False

def test_prime_num_one_is_not_prime():
    assert prime_num(1) is False



def test_prim_list_with_primes():
    assert prim([1, 2, 3, 4, 5, 6, 7]) == [2, 3, 5, 7]

def test_prim_list_without_primes():
    assert prim([4, 6, 8, 9]) == []

def test_prim_empty_list():
    assert prim([]) == []