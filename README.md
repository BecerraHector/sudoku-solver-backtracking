# Sudoku Solver

Resuelve sudokus 9x9 con backtracking, desde la línea de comandos.

## Cómo funciona

Para cada casilla vacía se prueban los números del 1 al 9 y se valida que no
se repitan en la fila, la columna ni el cuadro 3x3 correspondiente. Si un
número es válido se coloca y se sigue con la siguiente casilla; si el
algoritmo llega a un callejón sin salida, retrocede (*backtracking*) y prueba
el siguiente número.

## Uso

```bash
python sudoku_solver.py                      # usa el tablero de ejemplo (puzzles/facil.txt)
python sudoku_solver.py puzzles/dificil.txt   # resuelve un tablero propio
```

### Formato del archivo de tablero

Un `.txt` con 9 líneas de 9 caracteres. Usa `0` o `.` para las casillas vacías:

```
072530090
001020030
005900040
000000070
590040082
080000000
050003100
010060700
020019850
```

Se incluyen dos ejemplos en [`puzzles/`](puzzles): `facil.txt` y
`dificil.txt` (este último es el conocido "sudoku más difícil del mundo" de
Arto Inkala).

## Ejemplo de salida

```
$ python sudoku_solver.py
Cargando tablero desde: puzzles\facil.txt

Tablero inicial:
0 7 2 | 5 3 0 | 0 9 0
0 0 1 | 0 2 0 | 0 3 0
0 0 5 | 9 0 0 | 0 4 0
- - - - - - - - - - -
0 0 0 | 0 0 0 | 0 7 0
5 9 0 | 0 4 0 | 0 8 2
0 8 0 | 0 0 0 | 0 0 0
- - - - - - - - - - -
0 5 0 | 0 0 3 | 1 0 0
0 1 0 | 0 6 0 | 7 0 0
0 2 0 | 0 1 9 | 8 5 0

Tablero resuelto en 0.0213 s:
8 7 2 | 5 3 4 | 6 9 1
9 4 1 | 6 2 8 | 5 3 7
6 3 5 | 9 7 1 | 2 4 8
- - - - - - - - - - -
1 6 3 | 8 9 2 | 4 7 5
5 9 7 | 1 4 6 | 3 8 2
2 8 4 | 3 5 7 | 9 1 6
- - - - - - - - - - -
7 5 9 | 2 8 3 | 1 6 4
3 1 8 | 4 6 5 | 7 2 9
4 2 6 | 7 1 9 | 8 5 3
```

*(el tiempo de ejecución dependerá de tu máquina; `puzzles/dificil.txt` tarda
más porque tiene muchas menos pistas iniciales)*

Si el archivo tiene un formato inválido o el tablero tiene celdas
contradictorias, el programa lo indica y termina sin intentar resolverlo.

## Tests

```bash
pip install pytest
pytest
```

Cubren la validación de reglas (`es_valido`), la resolución completa de los
dos puzzles de ejemplo, un caso sin solución posible, y el parseo/validación
de archivos de tablero (formato inválido, celdas vacías con `.` o `0`,
conflictos entre pistas).

## Requisitos

- Python 3.9+
- Sin dependencias externas para usar el solver; `pytest` solo es necesario
  para correr los tests

## Licencia

MIT
