import pytest
from day_1 import calculate_common_id_product

def test_calculate_simple():
    assert calculate_common_id_product([1, 2, 3]) == 6

def test_calculate_same():
    assert calculate_common_id_product([1,1,1]) == 1

def test_calcuate_test_case():
    assert calculate_common_id_product([57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]) == 186276