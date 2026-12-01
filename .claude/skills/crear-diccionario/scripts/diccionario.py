#!/usr/bin/env python3
"""Valida y junta ficheros de diccionario en el formato de diccionarios-impl-ficheros.

    diccionario.py validar <fichero> [--iniciales abc] [--minimo N]
    diccionario.py juntar <carpeta-de-partes> [--salida FICHERO] [--titulo "Diccionario de español"]

`validar` es para quien escribe una parte: comprueba una sola y dice qué falla.
`juntar` lee todas las `parte-*.txt` de la carpeta, las valida como conjunto (aquí es
donde salen las repetidas ENTRE partes), las ordena y escribe el fichero final. Si hay
un solo problema no escribe nada: un diccionario a medio validar es peor que ninguno.

Las reglas duras son las de PruebasDeContratoDeFicheroDeDiccionario. No se usa el
lector Java a propósito, igual que en ese test: se comprueba el fichero contra el
formato, no contra una implementación.
"""
import argparse
import glob
import os
import sys
import unicodedata
from collections import Counter

BOM = b"\xef\xbb\xbf"


def clave(palabra):
    # Orden alfabético: las tildes no cuentan y la ñ va detrás de la n. Para un idioma
    # sin ñ la regla no estorba. La palabra va de desempate para que «el» y «él» salgan
    # siempre en el mismo orden.
    trozos = []
    for c in palabra:
        trozos.append("n￿" if c == "ñ" else unicodedata.normalize("NFD", c)[0])
    return ("".join(trozos), palabra)


def inicial(palabra):
    return "ñ" if palabra[0] == "ñ" else clave(palabra)[0][0]


def leer(ruta, entradas, problemas):
    """Añade a `entradas` las palabras de `ruta` y a `problemas` lo que incumpla el formato."""
    nombre = os.path.basename(ruta)
    crudo = open(ruta, "rb").read()
    if crudo.startswith(BOM):
        problemas.append(f"{nombre}: empieza por la marca BOM")
        crudo = crudo[len(BOM):]
    try:
        texto = crudo.decode("utf-8")
    except UnicodeDecodeError as e:
        problemas.append(f"{nombre}: no es UTF-8 válido ({e})")
        return
    for n, linea in enumerate(texto.splitlines(), 1):
        donde = f"{nombre}:{n}: «{linea}»"
        if not linea.strip() or linea.startswith("#"):
            continue
        if "=" not in linea:
            problemas.append(f"sin '=' -> {donde}")
            continue
        palabra, resto = linea.split("=", 1)
        significados = resto.split("|")

        # --- Lo que exige el contrato de formato ---
        if not palabra.strip():
            problemas.append(f"sin palabra delante del '=' -> {donde}")
            continue
        if "|" in palabra:
            problemas.append(f"'|' en la palabra -> {donde}")
        if any(not s.strip() for s in significados):
            problemas.append(f"significado vacío -> {donde}")
        if palabra != palabra.strip() or any(s != s.strip() for s in significados):
            problemas.append(f"espacios sobrantes -> {donde}")
        if palabra in entradas:
            problemas.append(f"repetida -> {donde}")
            continue

        # --- Lo que exigimos nosotros además, para que el diccionario sea homogéneo ---
        if palabra != palabra.lower():
            problemas.append(f"palabra con mayúsculas -> {donde}")
        if not all(c.isalpha() for c in palabra):
            problemas.append(f"palabra que no es una sola palabra de letras -> {donde}")
        if "=" in resto:
            problemas.append(f"'=' dentro de un significado -> {donde}")
        if any(s.strip() and (not s[0].isupper() or not s.endswith(".")) for s in significados):
            problemas.append(f"significado sin mayúscula inicial o punto final -> {donde}")

        entradas[palabra] = significados


def informe(entradas, problemas):
    ordenadas = sorted(entradas, key=clave)
    por_letra = Counter(inicial(p) for p in ordenadas)
    con_varios = sum(1 for s in entradas.values() if len(s) > 1)
    print(f"palabras: {len(ordenadas)}")
    print("por letra:", " ".join(f"{l}={c}" for l, c in sorted(por_letra.items(), key=lambda x: clave(x[0]))))
    print(f"con 2 o más significados: {con_varios} ({100 * con_varios / max(1, len(ordenadas)):.1f} %)")
    print(f"problemas: {len(problemas)}")
    for p in problemas:
        print("  ", p)
    return ordenadas, por_letra


def validar(args):
    entradas, problemas = {}, []
    leer(args.fichero, entradas, problemas)
    if args.iniciales:
        permitidas = {inicial(l) for l in args.iniciales.lower()}
        for palabra in entradas:
            if inicial(palabra) not in permitidas:
                problemas.append(f"no empieza por ninguna de «{args.iniciales}» -> {palabra}")
    if args.minimo and len(entradas) < args.minimo:
        problemas.append(f"hay {len(entradas)} palabras y se pedían al menos {args.minimo}")
    informe(entradas, problemas)
    return 1 if problemas else 0


def juntar(args):
    rutas = sorted(glob.glob(os.path.join(args.carpeta, "parte-*.txt")))
    if not rutas:
        print(f"No hay ningún parte-*.txt en {args.carpeta}")
        return 1
    entradas, problemas = {}, []
    for ruta in rutas:
        leer(ruta, entradas, problemas)
    ordenadas, _ = informe(entradas, problemas)
    if not args.salida:
        return 1 if problemas else 0
    if problemas:
        print("NO se escribe el fichero: hay problemas que arreglar antes")
        return 1
    with open(args.salida, "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# {args.titulo}\n")
        f.write("# Formato: palabra=significado1|significado2 (ver el README de diccionarios-impl-ficheros)\n")
        actual = None
        for palabra in ordenadas:
            if inicial(palabra) != actual:
                actual = inicial(palabra)
                f.write(f"\n# {actual.upper()}\n")
            f.write(palabra + "=" + "|".join(entradas[palabra]) + "\n")
    print(f"escrito: {args.salida}")
    return 0


def main():
    analizador = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ordenes = analizador.add_subparsers(dest="orden", required=True)

    v = ordenes.add_parser("validar", help="comprueba un solo fichero")
    v.add_argument("fichero")
    v.add_argument("--iniciales", help="letras por las que pueden empezar las palabras, p. ej. «bd»")
    v.add_argument("--minimo", type=int, help="número mínimo de palabras")
    v.set_defaults(funcion=validar)

    j = ordenes.add_parser("juntar", help="valida y junta todas las parte-*.txt de una carpeta")
    j.add_argument("carpeta")
    j.add_argument("--salida", help="fichero final; sin él solo valida e informa")
    j.add_argument("--titulo", default="Diccionario", help="primera línea de comentario del fichero")
    j.set_defaults(funcion=juntar)

    args = analizador.parse_args()
    sys.exit(args.funcion(args))


if __name__ == "__main__":
    main()
