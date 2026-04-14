import pytest

# ==========================
# SISTEMA PARA TESTEAR
# ==========================

def login(usuario, password):
    # BUG: no valida mayúsculas/minúsculas
    if usuario == "admin" and password == "1234":
        return True
    return False


def es_par(n):
    # BUG: devuelve mal para algunos casos
    if n % 2 == 0:
        return True
    else:
        return True  # BUG: siempre devuelve True


def dividir(a, b):
    # debe fallar con división por cero
    return a / b


def promedio(lista):
    # BUG: no controla lista vacía
    return sum(lista) / len(lista)


def calcular_total(precios):
    # BUG: no valida datos inválidos
    total = 0
    for p in precios:
        total += p
    return total


def password_valida(password):
    # BUG: debería validar más cosas
    return len(password) >= 8


# ==========================
# TESTS
# ==========================

# 1. Tests de login
class TestLogin:
    def test_login_correcto(self):
        assert login("admin", "1234") == True

    def test_login_usuario_incorrecto(self):
        assert login("user", "1234") == False

    def test_login_password_incorrecta(self):
        assert login("admin", "wrong") == False

    def test_login_vacio(self):
        assert login("", "") == False


# 2. Tests de es_par
class TestEsPar:
    @pytest.mark.parametrize("numero", [2, 4, 6, 100])
    def test_numero_par(self, numero):
        assert es_par(numero) == True

    @pytest.mark.parametrize("numero", [1, 3, 7, 99])
    def test_numero_impar(self, numero):
        # BUG DETECTADO: es_par() devuelve True para impares también
        resultado = es_par(numero)
        assert resultado == False, f"BUG: es_par({numero}) devolvió {resultado} en vez de False"

    def test_cero(self):
        assert es_par(0) == True


# 3. Tests de dividir
class TestDividir:
    def test_division_normal(self):
        assert dividir(10, 2) == 5.0

    def test_division_por_cero(self):
        with pytest.raises(ZeroDivisionError):
            dividir(10, 0)


# 4. Tests de promedio
class TestPromedio:
    def test_lista_normal(self):
        assert promedio([2, 4, 6]) == 4.0

    def test_lista_vacia_error(self):
        # BUG DETECTADO: promedio([]) lanza ZeroDivisionError en vez de manejar el caso
        with pytest.raises((ZeroDivisionError, ValueError)):
            promedio([])


# 5. Tests de calcular_total
class TestCalcularTotal:
    @pytest.mark.parametrize("precios,esperado", [
        ([10, 20, 30], 60),
        ([100, 200], 300),
    ])
    def test_lista_de_precios(self, precios, esperado):
        assert calcular_total(precios) == esperado

    def test_lista_vacia(self):
        assert calcular_total([]) == 0

    def test_datos_incorrectos(self):
        # BUG DETECTADO: calcular_total no valida tipos inválidos como strings
        with pytest.raises(TypeError):
            calcular_total([10, "veinte", 30])


# 6. Tests de password_valida
class TestPasswordValida:
    def test_password_valida(self):
        assert password_valida("mipassword123") == True

    def test_password_corta(self):
        assert password_valida("abc") == False

    def test_password_vacia(self):
        # BUG DETECTADO: password_valida("") devuelve False pero no lanza error ni valida formato
        assert password_valida("") == False