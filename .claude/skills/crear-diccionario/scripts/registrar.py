#!/usr/bin/env python3
"""Registra el diccionario de un módulo de datos para que diccionarios-impl-ficheros lo localice.

    registrar.py <módulo> --codigo EN --nombre Ingles --idioma inglés

Ejemplo: registrar.py proyectos/diccionario/datos/ingles --codigo EN --nombre Ingles --idioma inglés

Es la otra mitad del contrato del README de impl-ficheros: el fichero no basta, hay que
darlo a conocer. Crea lo que falte y no pisa nada que ya exista:

  - la clase DiccionarioDe<Nombre>, que implementa FicheroDeDiccionario;
  - su registro en META-INF/services, que es lo que lee el ServiceLoader;
  - DiccionarioDe<Nombre>Test, que hereda las pruebas de contrato;
  - en el pom, las dependencias que necesitan las tres cosas.

No ejecuta las pruebas: eso se hace después, con Maven.
"""
import argparse
import os
import sys

INTERFAZ = "com.curso.diccionarios.impl.ficheros.FicheroDeDiccionario"

CLASE = '''package {paquete};

import java.io.InputStream;

import com.curso.diccionarios.impl.ficheros.FicheroDeDiccionario;

/**
 * El diccionario de {idioma} que publica este proyecto.
 *
 * Nadie la instancia a mano: está registrada en META-INF/services y la encuentra
 * diccionarios-impl-ficheros con ServiceLoader. Por eso necesita el constructor
 * público sin argumentos que Java le pone por defecto.
 */
public class {clase} implements FicheroDeDiccionario {{

    static final String IDIOMA = "{codigo}";

    // Con la barra inicial la ruta es absoluta en el classpath; sin ella se buscaría en el paquete de esta clase
    private static final String FICHERO = "/{fichero}";

    @Override
    public String getIdioma() {{
        return IDIOMA;
    }}

    @Override
    public InputStream abrir() {{
        return getClass().getResourceAsStream(FICHERO);
    }}

}}
'''

PRUEBA = '''package {paquete};

import com.curso.diccionarios.impl.ficheros.formato.PruebasDeContratoDeFicheroDeDiccionario;

/**
 * Las pruebas de contrato de diccionarios-impl-ficheros, ejecutadas contra el
 * diccionario de {idioma}: que está registrado y que su fichero cumple el formato.
 */
class {clase}Test extends PruebasDeContratoDeFicheroDeDiccionario {{

    @Override
    protected String idiomaDelDiccionario() {{
        return {clase}.IDIOMA;
    }}

}}
'''

DEPENDENCIAS = '''    <dependencies>
        <!-- Para implementar FicheroDeDiccionario, que es como este diccionario se da a conocer -->
        <dependency>
            <groupId>com.curso</groupId>
            <artifactId>diccionarios-impl-ficheros</artifactId>
            <version>1.0.0</version>
        </dependency>
        <!-- Las pruebas de contrato de quien publica un diccionario, para ejecutarlas contra este -->
        <dependency>
            <groupId>com.curso</groupId>
            <artifactId>diccionarios-impl-ficheros</artifactId>
            <version>1.0.0</version>
            <type>test-jar</type>
            <scope>test</scope>
        </dependency>
        <!-- Un jar de pruebas no arrastra JUnit: hay que declararlo -->
        <dependency>
            <groupId>org.junit.jupiter</groupId>
            <artifactId>junit-jupiter</artifactId>
            <version>5.11.4</version>
            <scope>test</scope>
        </dependency>
    </dependencies>

'''


def escribir_si_falta(ruta, contenido):
    if os.path.exists(ruta):
        print(f"ya existe, no se toca: {ruta}")
        return
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-8", newline="\n") as f:
        f.write(contenido)
    print(f"creado: {ruta}")


def main():
    analizador = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    analizador.add_argument("modulo", help="carpeta del módulo de datos, p. ej. proyectos/diccionario/datos/ingles")
    analizador.add_argument("--codigo", required=True, help="idioma tal y como lo pide la aplicación: ES, EN…")
    analizador.add_argument("--nombre", required=True, help="idioma para el nombre de la clase, sin tildes ni eñes: Espanol, Ingles…")
    analizador.add_argument("--idioma", required=True, help="idioma para los comentarios: español, inglés…")
    args = analizador.parse_args()

    modulo = args.modulo.rstrip("/")
    pom = os.path.join(modulo, "pom.xml")
    if not os.path.exists(pom):
        sys.exit(f"{modulo} no es un módulo Maven: no tiene pom.xml")

    fichero = f"diccionario.{args.codigo.lower()}.txt"
    if not os.path.exists(os.path.join(modulo, "src/main/resources", fichero)):
        # Sin fichero la clase compilaría y solo fallaría al abrir: mejor decirlo aquí
        sys.exit(f"Falta src/main/resources/{fichero}: genera primero el diccionario")

    paquete = "com.curso.diccionarios.datos." + os.path.basename(modulo)
    clase = "DiccionarioDe" + args.nombre
    carpeta_del_paquete = paquete.replace(".", "/")
    datos = dict(paquete=paquete, clase=clase, codigo=args.codigo, fichero=fichero, idioma=args.idioma)

    escribir_si_falta(os.path.join(modulo, "src/main/java", carpeta_del_paquete, clase + ".java"), CLASE.format(**datos))
    escribir_si_falta(os.path.join(modulo, "src/test/java", carpeta_del_paquete, clase + "Test.java"), PRUEBA.format(**datos))

    registro = os.path.join(modulo, "src/main/resources/META-INF/services", INTERFAZ)
    nombre_completo = f"{paquete}.{clase}"
    if os.path.exists(registro) and nombre_completo not in open(registro, encoding="utf-8").read().split():
        # Dos clases registradas en un módulo son dos diccionarios, y si son del mismo idioma la aplicación no arranca
        sys.exit(f"{registro} ya registra otra clase. Revísalo a mano.")
    escribir_si_falta(registro, nombre_completo + "\n")

    texto = open(pom, encoding="utf-8").read()
    if "<artifactId>diccionarios-impl-ficheros</artifactId>" in texto:
        print(f"ya depende de diccionarios-impl-ficheros, no se toca: {pom}")
    elif "<dependencies>" in texto or texto.count("</project>") != 1:
        sys.exit(f"{pom} ya tiene dependencias propias. Añade a mano las de diccionarios-impl-ficheros (ver DEPENDENCIAS en este script).")
    else:
        with open(pom, "w", encoding="utf-8", newline="\n") as f:
            f.write(texto.replace("</project>", DEPENDENCIAS + "</project>"))
        print(f"dependencias añadidas: {pom}")


if __name__ == "__main__":
    main()
