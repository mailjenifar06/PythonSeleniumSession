from unittest import result

import pytest
from pycparser.ply.yacc import resultlimit
from selenium import webdriver
from selenium.webdriver.common.keys import Keys

@pytest.mark.parametrize('num,result',[(1,11),(2,22),(3,33)])
def test_calc(num,result):
    assert 11*num == result
