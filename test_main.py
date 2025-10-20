import pytest
from main import soma   

@pytest.mark.parametrize("a, b, resultado_esperado", [(2, 3, 5), (485, 138, 623)])
def test_soma(a, b, resultado_esperado):
    assert soma(a, b) == resultado_esperado
