from typing import Literal
import pytest
from calculadora_financeira import calcular_diferenca_juros

@pytest.mark.happy_path
@pytest.mark.parametrize(
    "capital, juros, tempo, situacao_esperada",
    [

        (1000.00, 5.0, 2.0, (2.5)),
        
        (5000.00, 3.5, 10.0, (302.99)),
        
        (2550.75, 4.2, 1.5, (1.67)),
        
        (100.00, 100.0, 1.0, (0)),
    ],
    ids=["inteiros_padrao", "longo_periodo", "valores_decimais", "taxa_alta"]
)

def test_calculo_diferenca_juros_cenarios_validos(capital: float, juros: float, tempo: float, situacao_esperada: float | Literal[0]):
    """Verifica se a função calcula corretamente o montante para diversos cenários válidos."""
    
    
 
    resultado = calcular_diferenca_juros(capital, juros, tempo)

    assert resultado == pytest.approx(situacao_esperada)


@pytest.mark.edge_cases
@pytest.mark.parametrize(
    "capital, juros, tempo, situacao_esperada",
    [
        # Caso 1: Taxa de juros zero não deve render juros.
        (1000.00, 0.0, 5.0, (0)),

        # Caso 2: Tempo zero não deve render juros.
        (1000.00, 5.0, 0.0, (0)),
        
        # Caso 3: Principal zero deve resultar em zero.
        (0.00, 10.0, 10.0, (0)),
    ],
    ids=["taxa_zero", "tempo_zero", "principal_zero"]
)
def test_calculo_diferenca_juros_casos_limites(capital, juros, tempo, situacao_esperada):
    """Verifica o comportamento da função com entradas de valor zero."""
    resultado = calcular_diferenca_juros(capital, juros, tempo)
    assert resultado == pytest.approx(situacao_esperada)


@pytest.mark.error_handling
@pytest.mark.parametrize(
    "capital, juros, tempo",
    [
        (-1000.00, 5.0, 2.0),  # Principal negativo
        (1000.00, -5.0, 2.0),   # Taxa negativa
        (1000.00, 5.0, -2.0),   # Tempo negativo
    ],
    ids=["principal_negativo", "taxa_negativa", "tempo_negativo"]
)
def test_juros_simples_levanta_erro_para_valores_negativos(capital, juros, tempo):
    """
    Verifica se a função levanta um ValueError para qualquer entrada negativa,
    e se a mensagem de erro está correta.
    """
    # Usamos o 'match' para garantir que a mensagem de erro contém o texto esperado.
    with pytest.raises(ValueError, match="devem ser valores não-negativos"):
        calcular_diferenca_juros(capital, juros, tempo)

@pytest.mark.error_handling
@pytest.mark.parametrize(
    "capital, juros, tempo",
    [
        # Caso 1: Enviando um texto como capital
        ("mil", 5.0, 2.0),
        # Caso 2: Enviando uma lista como taxa
        (1000, [5.0], 2.0),
        # Caso 3: Enviando uma lista de string como tempo
        (1000, 5.0, ["dois anos"]),
    ],
    ids=["capital_como_texto","juros_como_lista","tempo_como_lista_de_string"]
)

def test_juros_simples_levanta_erro_para_tipos_invalidos(capital, juros, tempo):
    """Verifica se a função levanta um TypeError ao receber tipos não-numéricos."""
    # O Python levantará um TypeError naturalmente ao tentar fazer contas com strings.
    # O teste garante que esse comportamento de falha esperado aconteça.
    with pytest.raises(TypeError, match="Os valores devem ser numéricos"):
        calcular_diferenca_juros(capital, juros, tempo)
