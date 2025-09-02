from typing import Literal
import pytest
from calculadora_financeira import calcular_juros_compostos

# Testes para a função calcular_juros_simples.

# Este arquivo de teste está organizado em três categorias lógicas:
# - happy_path: Testa os cenários de sucesso com entradas válidas e típicas.
# - edge_cases: Testa os casos limites e especiais (ex: valores zero).
# - error_handling: Testa se a função levanta as exceções corretas para entradas inválidas.



@pytest.mark.happy_path
@pytest.mark.parametrize(
    "capital, juros, tempo, situacao_esperada",
    [

        (1000.00, 5.0, 2.0, (102.50,1102.50)),
        
        (5000.00, 3.5, 10.0, (2052.99,7052.99)),
        
        (2550.75, 4.2, 1.5, (162.37,2713.12)),
        
        (100.00, 100.0, 1.0, (100.00,200)),
    ],
    ids=["inteiros_padrao", "longo_periodo", "valores_decimais", "taxa_alta"]
)

def test_calculo_juros_compostos_cenarios_validos(capital, juros, tempo: float, situacao_esperada):
    """Verifica se a função calcula corretamente o montante para diversos cenários válidos."""
    
    
 
    resultado = calcular_juros_compostos(capital, juros, tempo)

    assert resultado == pytest.approx(situacao_esperada)

@pytest.mark.edge_cases
@pytest.mark.parametrize("capital,juros,tempo,situacao_esperada",
                        [
                            (1000,0,1,(0,1000)),
                            (2000,10,0, (0,2000)),
                            (0,10,2,(0,0))
                        ],
                            ids=["taxa_zero", "tempo_zero", "principal_zero"]
                        )

def test_calcular_juros_compostos_parametrizados(capital: Literal[1000] | Literal[2000] | Literal[0],juros: Literal[0] | Literal[10],tempo: float,situacao_esperada: tuple[int, int]):
    resultado=calcular_juros_compostos(capital,juros,tempo)
    assert resultado== situacao_esperada





def test_calcular_juros_compostos_verificando_P_intorfloat():
    with pytest.raises(TypeError,match="O capital investido deve ser um número \(int ou float\)."):
        calcular_juros_compostos( "ola", 20, 1) 

        
def test_calcular_juros_compostos_verificando_R_intorfloat():
    with pytest.raises(TypeError,match="A taxa de juros deve ser um número \(int ou float\)."):
        calcular_juros_compostos( 1000, "ola", 1) 

def test_calcular_juros_compostos_verificando_T_intorfloat():
    with pytest.raises(TypeError,match="O tempo deve ser um número \(int ou float\)."):
        calcular_juros_compostos( 1000, 20, "ola") 


def test_calcula_juros_compostos_verificando_P_negativo():
    with pytest.raises(ValueError, match="O capital investido não pode ser negativo."):
        calcular_juros_compostos( -1000, 20, 1) 


def test_calcula_juros_compostos_verificando_R_negativo():
    with pytest.raises(ValueError, match="A taxa de juros não pode ser negativa."):
        calcular_juros_compostos( 1000, -20, 1) 


def test_calcula_juros_compostos_verificando_T_negativo():
    with pytest.raises(ValueError, match="O tempo não pode ser negativo."):
        calcular_juros_compostos( 1000, 20, -1) 






