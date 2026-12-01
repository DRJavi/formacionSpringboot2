# Encargo: una parte de un diccionario de {{IDIOMA}}

Vas a escribir una parte de un diccionario de {{IDIOMA}} de uso común (material de un
curso de programación). Otros agentes escriben otras letras a la vez; tú SOLO las tuyas.

- **Tus letras y cuántas palabras de cada una:** {{LETRAS_Y_CANTIDADES}}
- **Fichero que entregas:** `{{CARPETA}}/parte-{{N}}.txt`
- **Validador:** `python3 {{SCRIPT}} validar {{CARPETA}}/parte-{{N}}.txt --iniciales {{INICIALES}} --minimo {{MINIMO}}`

No toques nada fuera de `{{CARPETA}}`. Si necesitas ficheros auxiliares, créalos ahí con
el prefijo `p{{N}}-`.

## Formato (estricto: lo comprueba el validador)

Fichero de texto UTF-8 sin BOM, una palabra por línea:

    palabra=significado1|significado2

- La palabra va en minúsculas, con sus tildes y signos propios, y es una sola palabra (nada de locuciones ni guiones).
- `=` separa la palabra de los significados; `|` separa significados entre sí.
- Ni la palabra ni ningún significado llevan espacios al principio o al final (nada de `a = b` ni `x | y`).
- Dentro de un significado no puede aparecer `|` ni `=`.
- Ningún significado vacío: nada de `|` al final ni `||`.
- Ninguna palabra repetida.
- Sin líneas vacías, comentarios ni cabeceras: solo líneas de palabra. El orden da igual; se reordena al juntar.

Ejemplo (en español; tú escribes en {{IDIOMA}}):

    melón=Fruto grande, redondeado y de pulpa jugosa, generalmente con cáscara verde o amarilla.|Persona con pocas luces.
    manzana=Fruto del manzano.
    pie=Extremidad de la pierna que sirve para sostener el cuerpo y andar.|Base o parte en que se apoya algo.|Medida de longitud.

## Contenido

- Palabras y definiciones en {{IDIOMA}}: es un diccionario monolingüe.
- Palabras corrientes, de las que conoce cualquier hablante adulto: sustantivos, verbos, adjetivos y algunos adverbios, preposiciones, etc. Mezcla variada, no solo sustantivos.
- Solo lemas: la forma con la que la palabra entra en un diccionario. Nada de plurales, formas conjugadas, diminutivos ni nombres propios.
- Sin palabras malsonantes.
- Todas las palabras existen y están bien escritas. Ante la duda, no la pongas: nadie va a contrastarlas después con otro diccionario.
- Si una palabra tiene dos grafías admitidas, pon solo la más corriente.
- Definiciones redactadas por ti, al estilo de un diccionario: una frase de 5 a 20 palabras, que empieza por mayúscula y acaba en punto. NO copies definiciones de ningún diccionario publicado.
- No definas una palabra usando la propia palabra.
- Todas las partes tienen que leerse como un solo diccionario, así que sigue al pie de la letra las convenciones de estilo de las notas del idioma, al final.

### Cuántos significados

Apunta a que **una de cada tres** palabras, más o menos, tenga 2 o 3 significados, y el
resto uno. Decídelo **mientras escribes**: pon un segundo significado solo cuando sea
otro sentido de verdad (banco, hoja, cabo), no un matiz del primero.

Si al terminar te has pasado, **no recortes con un script** («quedarse con el primero»,
«quitar el más corto»): así se pierden justo las acepciones buenas. O lo dejas como
está, o relees y quitas a mano las que sean matices.

### Cuántas palabras

Las cantidades de arriba son el objetivo, no un suelo que haya que superar con holgura.
Pásate como mucho un 5 %.

## Cómo entregar

Escribe en tandas de 150 a 250 líneas (una letra o media letra por tanda) y concaténalas
en tu `parte-{{N}}.txt`. Antes de terminar pasa el validador de arriba y corrige hasta
que diga `problemas: 0`. No escribas tu propio validador.

Tu respuesta final: el número de palabras por letra y las incidencias que deba conocer
quien junta las partes (lemas discutibles, grafías alternativas, lo que hayas recortado).
No pegues el contenido.

## Notas del idioma

{{NOTAS_DEL_IDIOMA}}
