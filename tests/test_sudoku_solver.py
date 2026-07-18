import pytest

from sudoku_solver import (
    PUZZLES_DIR,
    cargar_tablero,
    es_valido,
    resolver_sudoku,
    validar_tablero_inicial,
)


def tablero_vacio():
    return [[0] * 9 for _ in range(9)]


def es_solucion_completa_valida(tablero):
    filas = tablero
    columnas = [[tablero[f][c] for f in range(9)] for c in range(9)]
    cuadros = [
        [tablero[bf + i][bc + j] for i in range(3) for j in range(3)]
        for bf in range(0, 9, 3)
        for bc in range(0, 9, 3)
    ]
    return all(sorted(grupo) == list(range(1, 10)) for grupo in filas + columnas + cuadros)


class TestEsValido:
    def test_permite_numero_en_tablero_vacio(self):
        assert es_valido(tablero_vacio(), 0, 0, 5) is True

    def test_rechaza_numero_repetido_en_fila(self):
        tablero = tablero_vacio()
        tablero[0][3] = 7
        assert es_valido(tablero, 0, 8, 7) is False

    def test_rechaza_numero_repetido_en_columna(self):
        tablero = tablero_vacio()
        tablero[2][4] = 9
        assert es_valido(tablero, 7, 4, 9) is False

    def test_rechaza_numero_repetido_en_cuadro(self):
        tablero = tablero_vacio()
        tablero[0][0] = 3
        assert es_valido(tablero, 2, 2, 3) is False

    def test_permite_mismo_numero_fuera_de_fila_columna_y_cuadro(self):
        tablero = tablero_vacio()
        tablero[0][0] = 3
        assert es_valido(tablero, 4, 4, 3) is True


class TestResolverSudoku:
    @pytest.mark.parametrize("nombre_archivo", ["facil.txt", "dificil.txt"])
    def test_resuelve_puzzles_de_ejemplo(self, nombre_archivo):
        tablero = cargar_tablero(PUZZLES_DIR / nombre_archivo)
        assert resolver_sudoku(tablero) is True
        assert es_solucion_completa_valida(tablero)

    def test_retorna_false_si_no_hay_solucion_posible(self):
        # Fila 0 usa 1-8 en las columnas 0-7, así que la columna 8 necesita un 9.
        # Ese 9 ya aparece en el mismo cuadro (fila 1, columna 6), por lo que
        # ninguna solución es posible aunque no haya conflicto directo entre pistas.
        tablero = tablero_vacio()
        tablero[0] = [1, 2, 3, 4, 5, 6, 7, 8, 0]
        tablero[1][6] = 9

        assert resolver_sudoku(tablero) is False


class TestCargarTablero:
    def test_carga_tablero_valido(self, tmp_path):
        archivo = tmp_path / "tablero.txt"
        archivo.write_text(
            "\n".join(
                [
                    "123456789",
                    "000000000",
                    "000000000",
                    "000000000",
                    "000000000",
                    "000000000",
                    "000000000",
                    "000000000",
                    "000000000",
                ]
            )
        )

        tablero = cargar_tablero(archivo)

        assert tablero[0] == [1, 2, 3, 4, 5, 6, 7, 8, 9]
        assert tablero[1] == [0] * 9

    def test_acepta_punto_como_celda_vacia(self, tmp_path):
        archivo = tmp_path / "tablero.txt"
        archivo.write_text("\n".join(["........."] * 9))

        tablero = cargar_tablero(archivo)

        assert tablero == tablero_vacio()

    def test_rechaza_numero_incorrecto_de_lineas(self, tmp_path):
        archivo = tmp_path / "tablero.txt"
        archivo.write_text("\n".join(["000000000"] * 8))

        with pytest.raises(ValueError, match="9 líneas"):
            cargar_tablero(archivo)

    def test_rechaza_linea_con_largo_incorrecto(self, tmp_path):
        archivo = tmp_path / "tablero.txt"
        lineas = ["000000000"] * 8 + ["00000000"]
        archivo.write_text("\n".join(lineas))

        with pytest.raises(ValueError, match="9 celdas"):
            cargar_tablero(archivo)

    def test_rechaza_caracter_invalido(self, tmp_path):
        archivo = tmp_path / "tablero.txt"
        lineas = ["000000000"] * 8 + ["00000000x"]
        archivo.write_text("\n".join(lineas))

        with pytest.raises(ValueError, match="carácter inválido"):
            cargar_tablero(archivo)


class TestValidarTableroInicial:
    def test_no_lanza_error_con_tablero_valido(self):
        tablero = cargar_tablero(PUZZLES_DIR / "facil.txt")
        validar_tablero_inicial(tablero)  # no debe lanzar

    def test_lanza_error_si_hay_conflicto_en_fila(self):
        tablero = tablero_vacio()
        tablero[0][0] = 5
        tablero[0][8] = 5

        with pytest.raises(ValueError, match="conflicto"):
            validar_tablero_inicial(tablero)
