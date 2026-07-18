"""Resuelve sudokus 9x9 por backtracking desde la línea de comandos."""

import argparse
import sys
import time
from pathlib import Path

Tablero = list[list[int]]

PUZZLES_DIR = Path(__file__).parent / "puzzles"


def es_valido(tablero: Tablero, fila: int, columna: int, num: int) -> bool:
    for i in range(9):
        if tablero[fila][i] == num or tablero[i][columna] == num:
            return False

    inicio_fila = (fila // 3) * 3
    inicio_columna = (columna // 3) * 3
    for i in range(3):
        for j in range(3):
            if tablero[inicio_fila + i][inicio_columna + j] == num:
                return False

    return True


def resolver_sudoku(tablero: Tablero) -> bool:
    for fila in range(9):
        for columna in range(9):
            if tablero[fila][columna] == 0:
                for num in range(1, 10):
                    if es_valido(tablero, fila, columna, num):
                        tablero[fila][columna] = num

                        if resolver_sudoku(tablero):
                            return True

                        tablero[fila][columna] = 0  # Backtracking

                return False
    return True


def imprimir_tablero(tablero: Tablero) -> None:
    for fila in range(9):
        if fila % 3 == 0 and fila != 0:
            print("- - - - - - - - - - -")
        for columna in range(9):
            if columna % 3 == 0 and columna != 0:
                print("|", end=" ")
            print(tablero[fila][columna], end=" ")
        print()


def cargar_tablero(ruta: Path) -> Tablero:
    """Lee un tablero desde un .txt: 9 líneas de 9 celdas ('0' o '.' para vacías)."""
    lineas = [linea.strip() for linea in ruta.read_text(encoding="utf-8").splitlines() if linea.strip()]
    if len(lineas) != 9:
        raise ValueError(f"se esperaban 9 líneas con celdas, se encontraron {len(lineas)}")

    tablero: Tablero = []
    for i, linea in enumerate(lineas, start=1):
        celdas = linea.replace(" ", "")
        if len(celdas) != 9:
            raise ValueError(f"la línea {i} debe tener 9 celdas, tiene {len(celdas)}")

        fila = []
        for c in celdas:
            if c in "0.":
                fila.append(0)
            elif c.isdigit():
                fila.append(int(c))
            else:
                raise ValueError(f"carácter inválido '{c}' en la línea {i}")
        tablero.append(fila)

    return tablero


def validar_tablero_inicial(tablero: Tablero) -> None:
    """Revisa que las celdas ya llenas no choquen entre sí antes de resolver."""
    for fila in range(9):
        for columna in range(9):
            num = tablero[fila][columna]
            if num == 0:
                continue
            tablero[fila][columna] = 0
            ok = es_valido(tablero, fila, columna, num)
            tablero[fila][columna] = num
            if not ok:
                raise ValueError(f"conflicto en fila {fila + 1}, columna {columna + 1} (valor {num})")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Resuelve un sudoku 9x9 usando backtracking."
    )
    parser.add_argument(
        "archivo",
        nargs="?",
        type=Path,
        help="Ruta a un .txt con el tablero (9 líneas de 9 celdas, '0' o '.' para vacías). "
        "Si se omite, usa puzzles/facil.txt.",
    )
    args = parser.parse_args()

    ruta = args.archivo or PUZZLES_DIR / "facil.txt"
    print(f"Cargando tablero desde: {ruta}\n")

    try:
        tablero = cargar_tablero(ruta)
        validar_tablero_inicial(tablero)
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)

    print("Tablero inicial:")
    imprimir_tablero(tablero)

    inicio = time.perf_counter()
    resuelto = resolver_sudoku(tablero)
    duracion = time.perf_counter() - inicio

    if resuelto:
        print(f"\nTablero resuelto en {duracion:.4f} s:")
        imprimir_tablero(tablero)
    else:
        print("\nNo se pudo resolver: el tablero no tiene solución.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
