from operaçoes import *
import pytest

def test_somar_valores_10_e_20():
    assert somar(10, 20) == 30
    
def test_subtrair_valores_negativos():
    assert subtrair(-1, -1) == 0

def test_ultiplicar_valores():
    assert multiplicar(5, 5) == 25

def test_dividir_valores():
    assert dividir(20, 4) == 5
    
def test_inicializar():
    assert teste() == "TESTE"
    
def test_dividir_valor_por_zero():
    with pytest.raises(ZeroDivisionError):
        dividir(10, 0)