import pytest


#Sumatoria positivos:
from src.funcs import sumatoria_positivos

@pytest.mark.parametrize("lista_entrada, resultado_esperado", [
    #Caso 1: lista vacía
    ([], 0), 
    #Caso 2: solo números negativos:
    ([-1, -3, -5, -10], 0),
    #Caso 3: solo números positivos:
    ([1, 2, 3, 4], 10),
    #Caso 4: Mixta 1
    ([-1, 2, -3, 4], 6),
    #Caso 5: Mista 2 (con el número 0)
    ([0, 1, -2], 1),
])
def test_sumatoria_positivos(lista_entrada, resultado_esperado):
    assert sumatoria_positivos(lista_entrada) == resultado_esperado

#Es Palindromo:
from src.funcs import es_palindromo

@pytest.mark.parametrize("string_entrada, resultado_esperado", [
    #Palabra simple:
    ("ala", True),
    
    #Frase con espacios y mayúsculas (sin tilde):
    ("Dabale arroz a la zorra el abad", True),
    
    #Frase con espacios y mayúsculas (con tilde):
    ("Dábale arroz a la zorra el abad", False),
    
    #Palabra no palíndroma:
    ("Hola", False),
    
    #Cadena vacía:
    ("", True),
    
    #Un sólo caracter:
    ("Q", True),
    
    #Palabra larga palíndroma:
    ("Sometemos", True),
    
    #Espacios internos:
    ("ab b a", True),
    
    #Números en formato string:
    ("012343210", True),
    
], ids=["palabra_Simple", "frase_Con_Espacios_Y_Mayúsculas_NoTilde", "frase_Con_Espacios_Y_Mayúsculas_ConTilde", "palabra_No_Palíndroma",
"cadena_Vacía", "un_Solo_Carácter", "palabra_Larga_Palíndroma", "espacios_Internos", "números_En_Formato_String"
])
def test_es_palindromo(string_entrada, resultado_esperado):
    assert es_palindromo(string_entrada) == resultado_esperado 


#Máximo seguro:

from src.funcs import maximo_seguro

@pytest.mark.parametrize("lista_Nums, num_Maximo", [
    #Lista vacía
    ([], ValueError),
    
    #lista con ints:
    ([1, 2, 3, 4, 5], 5),
    
    #lista de floats:
    ([0.5, 2.1, 3.2, 5.6], 5.6),
    
], ids = ["lista vacía", "lista de ints", "lista de floats"]) 
def test_maximo_seguro(lista_Nums, num_Maximo):
    if isinstance(num_Maximo, type):
        with pytest.raises(num_Maximo):
            maximo_seguro(lista_Nums)
    else:
        assert maximo_seguro(lista_Nums) == num_Maximo


#Contar Palabras:
from src.funcs import contar_palabras

@pytest.mark.parametrize("diccionario_Palabras, conteo_Palabras", [
    #Diccionario vacío:
    ("", {}),
    
    #Diccionario con una repetición:
    ("Python", {"python": 1}), 
    
    #Diccionario mixto:
    ("Que tal que tal que", {"que": 3, "tal": 2}),
    
    #"Hola hola":
    ("hola hola", {"hola": 2}),
], ids = ("diccionario_vacio", "1_repeticion", "mixto", "Hola hola"))
def test_contar_palabras(diccionario_Palabras, conteo_Palabras):
    assert contar_palabras(diccionario_Palabras) == conteo_Palabras
    

#Filtrar Aprobados:

from src.funcs import filtrar_aprobados

@pytest.mark.parametrize("alumno_Notas, resultado", [
    #Suspensos:
    ([("Antonio", 3), ("Beatriz", 4)], []),
    
    #Limite de 5:
    ([("Carlos", 4.9), ("Daniela", 5)], ["Daniela"]),
    
    #Aprobado con decimales
    ([("Esteban", 5.5), ("Florentina", 6.3)], ["Esteban", "Florentina"]),
    
    #Aprobado con 10:
    ([("Guillermo", 7), ("Hannah", 10)], ["Guillermo", "Hannah"]),
    
], ids = ("Suspenso", "Igual que 5", "Decimales", "Superior a 5"))
def test_filtrar_aprobados(alumno_Notas, resultado):
    assert filtrar_aprobados(alumno_Notas) == resultado
    

#Normalizar email

from src.funcs import normalizar_email

@pytest.mark.parametrize("usuario, dominio", [
    #Caso invalido
    (("strangerthings#gmail.com", ValueError)),
    
    #Caso valido - minusculas:
    (("hpotter90@gmail.com", ("hpotter90", "gmail.com"))),
    
    #Caso valido - mayúsculas
    (("CalamardoAmigoMio@hotmail.com", ("calamardoamigomio", "hotmail.com"))),
], ids = ["Caso invalido", "Caso válido - minúsculas", "Caso válido - mayúsculas"])

def test_normalizar_email(usuario, dominio):
    if dominio == ValueError:
        with pytest.raises(ValueError):
            normalizar_email(usuario)
    else:
        assert normalizar_email(usuario) == dominio
        

#Factorial iterativo con control de errores:

from src.funcs import factorial

@pytest.mark.parametrize("num_Int, resultado", [
    #Probamos los casos ofrecidos en el enunciado:
    (0,1),
    (1,1),
    (5,120),
    
    #Probamos con números negativos:
    (-1, ValueError),
    (-2, ValueError),
], ids = ["cero_uno", "uno_uno", "cinco_cientoveinte", "menos_uno", "menos_2"])

def test_factorial(num_Int, resultado):
    if resultado == ValueError:
        with pytest.raises(ValueError):
            factorial(num_Int)
    else:
        assert factorial(num_Int) == resultado
        

#Media aritmética:

from src.funcs import media

@pytest.mark.parametrize("lista_Nums, media_Nums", [
    #Lista Vacía:
    ([], ValueError),
    
    #Lista números negativos:
    ([-1, -2, -3, -4], -2.5),
    
    #Lista números positivos:
    ([5, 6, 7, 8, 9, 10], 7.5),
    
], ids = ["lista_vacia", "números_negativos", "numeros_positivos"])

def test_media(lista_Nums, media_Nums):
    if media_Nums == ValueError:
        with pytest.raises(ValueError):
            media(lista_Nums)
    else:
        assert media(lista_Nums) == pytest.approx(media_Nums)