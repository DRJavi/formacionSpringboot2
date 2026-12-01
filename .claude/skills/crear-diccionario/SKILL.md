---
name: crear-diccionario
description: Crea (o amplía) y publica un diccionario monolingüe para el proyecto `proyectos/diccionario` del curso — miles de palabras con sus significados en el formato `palabra=sig1|sig2` de `diccionarios-impl-ficheros`, más la clase, el registro y las pruebas de contrato que hacen que la aplicación lo encuentre. Úsala cuando pidan generar el diccionario de un idioma (inglés, francés…), rehacer el de español, validar o juntar ficheros de diccionario, o adaptar un módulo de datos a un cambio del contrato.
---

# Crear un diccionario

Un diccionario de miles de palabras no se escribe de un tirón: se reparte por letra
inicial entre agentes en paralelo, cada uno valida su parte, y al final se junta y se
valida el conjunto. El de español (6447 palabras) salió así en unos ocho minutos.

## Dónde va y cómo se llama

    proyectos/diccionario/datos/<idioma>/src/main/resources/diccionario.<código>.txt

`<idioma>` es el nombre del módulo Maven (`espanol`, `ingles`) y `<código>` el ISO de dos
letras (`es`, `en`). Si el módulo del idioma no existe todavía, no lo crees por tu cuenta:
hay que darlo de alta en el `pom.xml` padre, y eso se pregunta antes.

El contrato lo fija `proyectos/diccionario/diccionarios/impl-ficheros/README.md` y lo
comprueba `PruebasDeContratoDeFicheroDeDiccionario`. Tiene **dos mitades**: que el
fichero cumpla el formato (pasos 1 a 5) y que el diccionario esté registrado para que la
aplicación lo localice sola (paso 6). Un fichero perfecto sin registrar no aparece.

**Empieza siempre releyendo ese README y esa clase de pruebas.** El contrato ya cambió
una vez desde que se escribió esta skill (se añadió el registro). Los dos scripts
replican lo que decía entonces: `diccionario.py` las reglas del formato y `registrar.py`
la clase y las dependencias. Si el contrato ha cambiado, cámbialos con él, y hazlo antes
en el diccionario de español, que es el de referencia, para ver pasar las pruebas.

## Pasos

### 1. Repartir las letras

Reparte **por letra inicial**: es lo único que garantiza que dos agentes no escriban la
misma palabra. Entre 500 y 600 palabras por agente; con más, tardan mucho más que el
resto y todo el trabajo espera por ellos.

Las letras no pesan igual. Reparto que funcionó para español, en % de las palabras:

| Agente | Letras | % |
|---|---|---|
| 1 | a | 11 |
| 2 | b 4, d 7 | 11 |
| 3 | c | 13 |
| 4 | e 8, f 3,5 | 11,5 |
| 5 | g 3, h 2,5, i 4, j 1 | 10,5 |
| 6 | l 3, m 6, n 1,5 | 10,5 |
| 7 | o 2, p 9 | 11 |
| 8 | q 0,5, r 5, s 5,5 | 11 |
| 9 | t 5, u 0,7, v 2,5, z 0,6, y entre k ñ w x y 0,5 | 9,5 |

La **c** fue la última en llegar con diferencia: en español pártela en dos agentes
(`ca`–`cn` y `co`–`cz`, con `ch` en el primero). Para otro idioma rehaz la tabla con el
peso de sus iniciales y parte igual cualquier letra que pase de 600 palabras.

Reparto que funcionó para inglés, en palabras sobre un objetivo de 5000 (diez agentes):

| Agente | Letras |
|---|---|
| 1 | s de `sa` a `sk` 275, v 75, j 50, k 50, q 25, y 20, z 10, x 3 |
| 2 | s de `sl` a `sz` 275, o 125, u 100, n 100 |
| 3 | c 475 |
| 4 | p 425 |
| 5 | a 325, e 200 |
| 6 | b 300, d 300 |
| 7 | m 250, r 275 |
| 8 | t 275, f 225 |
| 9 | h 175, i 200, g 150 |
| 10 | l 175, w 150 |

El agente 1 fue el último con diferencia, y no por tamaño: ocho letras distintas cuestan
más que una grande. No juntes más de cuatro letras en un agente.

Las cantidades que pidas son las que quieres: **no añadas margen**. Con mínimos y margen
se pidieron ~5100 de español y llegaron 6447; con objetivo exacto y tope del 5 % se
pidieron 5008 de inglés y llegaron 5112.

### 2. Encargar las partes

Crea una carpeta de trabajo en el scratchpad. Por cada agente, rellena
`encargo-de-parte.md` (las marcas `{{...}}`) y lánzalos **todos en el mismo mensaje**,
como agentes nuevos de propósito general: no necesitan el contexto de la conversación.

`{{SCRIPT}}` es la ruta absoluta de `scripts/diccionario.py`. Dárselo importa: en la
primera ocasión no lo tenían y cada uno de los nueve escribió su propio validador.

`{{NOTAS_DEL_IDIOMA}}` fija lo que cada agente decidiría por su cuenta y de forma
distinta. No dejes ninguna elección abierta («británica o estadounidense, la que
quieras»): los agentes no se ven entre sí. Como mínimo:

- **Variante ortográfica**, una sola, también dentro de las definiciones.
- **Cómo empieza una definición** según la categoría. En el de inglés no se fijó y unos
  verbos salieron «To make…» y otros «Make…», unos sustantivos «A building…» y otros
  «Building…».
- **Qué formas no son lema** en ese idioma y qué caracteres no valen en la palabra.

Las que se usaron para inglés, con lo que faltaba ya añadido:

    - Ortografía estadounidense en palabras y definiciones (color, center, gray).
    - Verbos: lema sin «to» (run) y definición que empieza por «To …».
    - Sustantivos: definición que empieza por artículo («A …», «The …»).
    - Todo en minúsculas: fuera las palabras que solo existen con mayúscula (I, días, meses, gentilicios).
    - Nada de palabras con guion ni apóstrofo.

Para español no hicieron falta: no hay variante que elegir y el estilo salió uniforme.

### 3. Mientras trabajan

No leas sus transcripciones. El avance se ve en disco:

    wc -l <carpeta>/*.txt
    python3 scripts/diccionario.py juntar <carpeta>

Un agente que no tiene nada en disco a los dos minutos no está atascado: suele estar
redactando la primera tanda.

`juntar` se puede lanzar las veces que haga falta. Si corre prisa, escribe el fichero
final con las partes que haya y regenéralo cuando lleguen las demás —pero di qué letras
faltan, porque un diccionario sin la C parece completo y no lo está.

### 4. Juntar y validar

    python3 scripts/diccionario.py juntar <carpeta> \
        --salida proyectos/diccionario/datos/<idioma>/src/main/resources/diccionario.<código>.txt \
        --titulo "Diccionario de <idioma>"

Ordena alfabéticamente (tildes ignoradas, ñ tras la n), pone un comentario por letra y
**no escribe nada si queda un solo problema**. Aquí es donde aparecen las repetidas entre
partes, que ningún agente puede ver.

### 5. Revisar lo que el script no ve

El script solo mira el formato. Antes de dar el diccionario por bueno:

- **Lee una muestra** repartida por todo el fichero (`awk 'NR%190==0'`), no solo el principio.
- **Lee las incidencias** de cada agente: ahí cuentan qué recortaron y qué lemas son discutibles.
- **Variante ortográfica mezclada**: busca en el fichero final las grafías de la variante que no elegiste (`grep -ciE '\b(colour|centre|grey)'`). En inglés apareció un `grey` suelto dentro de una definición.
- **Grafías dobles** entre partes: `kiosco`/`quiosco`, `yedra`/`hiedra`, `yudo`/`judo`. No son repetidas para el script, pero sí para quien lo lee.
- **Pares que solo cambian en la tilde** (`si`/`sí`, `el`/`él`, `revolver`/`revólver`): son palabras distintas y están bien, salvo que el lector del diccionario normalice tildes al buscar. Compruébalo en `impl-ficheros` antes de decidir.

Y al contarlo, di lo que **no** está comprobado: que las palabras existen y están bien
escritas no lo ha contrastado nadie (en esta máquina no hay `hunspell` ni `aspell`).

### 6. Registrar el diccionario y pasar las pruebas de contrato

    python3 scripts/registrar.py proyectos/diccionario/datos/<idioma> \
        --codigo EN --nombre Ingles --idioma inglés

`--codigo` es el idioma tal y como lo pide la aplicación (`ES`, `EN`: los de
`DiccionariosDePrueba` en `diccionarios-api`). Crea, sin pisar nada que ya exista:

- `DiccionarioDe<Nombre>`, que implementa `FicheroDeDiccionario` y abre el fichero;
- su registro en `src/main/resources/META-INF/services/com.curso.diccionarios.impl.ficheros.FicheroDeDiccionario`;
- `DiccionarioDe<Nombre>Test`, que hereda las pruebas de contrato y solo dice el idioma;
- en el `pom.xml`, la dependencia de `diccionarios-impl-ficheros`, su `test-jar` y JUnit.

Después hay que **ver pasar las pruebas**, y verlas de verdad:

    C=<scratchpad>/copia
    mkdir -p $C && rsync -a --delete --exclude target --exclude .git proyectos/diccionario/ $C/
    cd $C && mvn -pl datos/<idioma> -am verify

- **En una copia, no en el proyecto.** VS Code compila con su propio compilador en los
  mismos `target/` que Maven. Mientras el IDE no ha resuelto un pom recién cambiado deja
  ahí clases con «Unresolved compilation problem», Maven las da por buenas y surefire
  falla con `TestEngine with ID 'junit-jupiter' failed to discover tests` y un
  `NoClassDefFoundError` de una clase sin paquete. No es un fallo del código. La copia sin
  `target/` lo evita sin hacer `mvn clean` bajo los pies del IDE.
- **Con `-am` y hasta `verify`.** Las pruebas de contrato viajan en el `test-jar` de
  `impl-ficheros`, que no está en `~/.m2`: hay que construirlo en la misma ejecución, y
  el jar no existe antes de la fase `package`.
- **Son 11 pruebas por diccionario.** Si salen 0, no se han descubierto: no es un verde.

Antes de fiarte del verde, rompe algo **en la copia** y comprueba que se pone rojo: vacía
el fichero de registro (deben fallar las 11) y añade al diccionario una línea sin `=`,
una palabra repetida y un `|` final (deben fallar 3, cada una diciendo su línea).

## Lo que salió mal la primera vez

- **Polisemia inflada y recortada a ciegas.** Se pidió «25-35 % con varios significados»
  como rango obligatorio. Los agentes escribieron un 45-50 % y luego bajaron al rango con
  un script que se quedaba con el primer significado, sin releer. Se perdieron acepciones
  buenas. Por eso el encargo ahora da la proporción como orientación y prohíbe el recorte
  automático.
- **Un 26 % de palabras de más**, por pedir mínimos con margen encima.
- **Nueve validadores distintos**, uno por agente, cada uno con su criterio de orden.
  Ahora hay uno solo y el orden se decide al juntar.

## Lo que no hace esta skill

No commitea. No da de alta módulos nuevos en el `pom.xml` padre ni toca el de
`impl-ficheros`: del `pom.xml` solo añade al módulo de datos las tres dependencias del
paso 6. Tampoco hace `mvn install`: las pruebas se ejecutan en el reactor.
