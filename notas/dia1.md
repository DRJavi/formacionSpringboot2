
# Que es Spring/Spring Boot?

Spring es un framework... que aporta INVERSION DE CONTROL. Es un contenedor de Inversión de Control. Igual qe ANGULAR!

Este framework tiene más de 200 librerías.
Esas librerías (que yo elijo) me ayudan a crear distintos tipos de proyectos... y a integrarme con otras tecnologías y herramientas según mis necesidades.

Spring NO SOLO SIRVE para montar microservicios, servicios web, aplicaciones web... Puedo montar apps de consola, puedo montar ETLs... muchos tipos de apps (escritorio, por ejemplo).

NO ESTA ATADO A MICROSERVICIOS/APIS REST.. ni nada de eso.

## Un producto de software POR DEFINICION es un producto sujeto a cambios y mantenimientos.

Cohesión / Acoplamiento
- Cohesión: Qué tan relacionadas están las responsabilidades dentro de un módulo o clase.
- Acoplamiento: Qué tan dependientes son los módulos o clases entre sí.

En general, buscamos alta cohesión y bajo acoplamiento para que nuestro software sea más mantenible y flexible.

Hoy en día, hemos abandonado en gran medida el desarrollo de software monolítico y cerrado, y nos movemos hacia arquitecturas más flexibles y mantenibles, arquitecturas de COMPONENTES DESACOPLADOS (una arquitectura de microservicios simplemente es una arquitectura de componentes desacoplados). Por ejemplo, hoy en día está tirando mucho los MONOLITOS de componentes desacoplados.

Hay ciertos principios que se han ido desarrollando en el mundo del software, orientados a mejorar la mantenibilidad, flexibilidad y calidad del código.. y todos ellos(o la mayía intentando simplemente controlar el acoplamiento y la cohesión de los componentes).
Entre ellos destancan los princpios SOLID.

SOLID:
- S: Single Responsibility Principle (Principio de Responsabilidad Única)
- O: Open/Closed Principle (Principio de Abierto/Cerrado)
- L: Liskov Substitution Principle (Principio de Sustitución de Barbara Liskov)
- I: Interface Segregation Principle (Principio de Segregación de Interfaces)
- D: Dependency Inversion Principle (Principio de Inversión de Dependencias)



## Principio de la inversión de la dependencia.

Un componente de alto nivel de un sistema no debe depender de implementaciones concretas de componentes de bajo nivel. Ambos deben depender de abstracciones (interfaces).

## Patrón de inyección de dependencias.

Una clase NUNCA debe crear instancias de los objetos que necesita...
En su lugar, le deben ser sumnistradas desde el exterior.

## Inversión de control.

> Imaginad este sistema: Una ETL (Extract, Transform, Load) es un script para coger datos de un sitio y llevarlos a otro.
> El típico programa que corre a las 3am para cargar un sistema con datos de otro... desde otras fuentes.

> Acerca de ese sistema: REQUISITOS FUNCIONALES: (1)
    > Quiero que cargue datos de personas de un fichero excel.
    > Ah! Importante y que mande un email al comenzar el proceso.
    > Si una persona tiene menos de 18 años, que no lo cargue en el sistema. Que lo deje en un fichero de menores de edad separado.
    > Por cierto.. de una persona en el excel viene: Nombre, DNI y Fecha de nacimiento.
    > Tendremos que calcular la edad
    > Espera.. y de hecho, que mande un email al finalizar el proceso también.
    > Validaremos el DNI.. si no es válid: NO lo cargaremos en el sistema y lo dejaremos en un fichero de errores.
    > Iremos guardando las personas en una BBDD (Base de Datos)
    > Si en la BBDD existe, que el programa sea IDEMPOTENTE!
    > Y ya!

IDEMPOTENTE?
Que si una operación trato de realizarse varias veces con los mismos datos, el resultado será el mismo que si se hubiera realizado una sola vez.
En nuestro caso, que si intento cargar una persona que ya existe en la BBDD, el resultado será el mismo que si no lo hubiera intentado cargar de nuevo... se ignoraría!

> Desarrollemos el flujo del programa:
> 10 - Mandar un email al comenzar el proceso.
> 20 - Abrir el fichero Excel si existe, si no, terminar el proceso.
> 30 - Abrir conexión a BBDD
> 40 - Para cada persona del excel: BUCLE!
>   50 - Calcular la edad de la persona.
>   60 - Si es menor de 18, guardarla en el fichero de menores de edad y continuar con la siguiente persona. CONDICIONAL
>   70 - Si no:
>      80 - Validar el DNI.
>      90 - Si el DNI no es válido, guardarla en el fichero de errores y continuar con la siguiente persona.
>     100. Si es válido:
>        110. Intentar guardarla en la BBDD (respetando la idempotencia).
> 120 - Email al finalizar el proceso.

QUE TIPO DE PARADIGMA HEMOS APLICADO AQUI? IMPERATIVO PURO (BUCLES, IFs, GOTOs)


# Paradigma de programación:

Nombre hortera con el que los desarrolladores se refieren a la forma en la que usan un lenguaje para expresar un trabajo:
- Imperativo
- Procedural
- Funcional
- Orientado a objetos

Java admite paradigma imperativo? POR SUPUESTO,... casi todo el código que escribimos es IMPERATIVO!
La cosita... es que ODIAMOS EL PARADIGMA IMPERATIVO... cada día más.

Y es que esto de los paradigmas también lo tenemos en los lenguajes humanos... Y el imperativo da asquete!

> Federico: IF hay algo que no sea una silla debajo de la ventana:
>   Federico: QUITALO!                               IMPERATIVO
> Federico: IF no hay una silla debajo de la ventana:
    > Federico IF NOT SILLA (silla==FALSE): 
        > GOTO IKEA!
        > Compra silla!
>    Federico pon una silla debajo de la ventana!    IMPERATIVO

Este es el problema de los lenguajes imperativos... Me centro en lo que Federico debe hacer para llear a mi objetivo... Pero he perdido de vista el objetivo: NO LO HE EXPLICITADO EN NINGUN SITIO: 

> OBJETIVO: QUE HAYA UNA SILLA DEBAJO DE LA VENTANA!

Y hay paradigmas que nos permiten centrarnos en el objetivo en lugar de en los pasos concretos para alcanzarlo: DECLARATIVO

> Federico, debajo de la ventana tiene que haber una silla. Es tu responsabilidad.          ESTO ES IMPERATIVO? NO
> Solo le digo como son las cosas y lo que espera de él. ESTO ES DECLARATIVO!

Y tiene algo muy bonito el lenguaje declarativo:
- DELEGO EN FEDERICO LA RESPONSABILIDAD DE determinar el PLAN NECESARIO para que haya una silla debajo de la ventana (eso si... necesito un Federico un poco más espabilao!)
- EL LENGUAJE DECLARATIVO EN SI MISMO ES IDEMPOTENTE!

JAVA admite lenguaje DECLARATIVO? YA VES TRUZ!!!! QUE SI!
Cómo? ANOTACIONES!

Hoy en día, ponemos más anotaciones en los ficheros que líneas de código imperativo.
Springboot entre otras cosa, es una librería que nos permite usar anotaciones para configurar nuestro proyecto de manera declarativa.

# Inversión de control:
Es un modelo de programación, por el cuál DELEGO LA RESPONSABILIDAD DE ESCRIBIR / DETERMINAR EL FLUJO de mi app a un externo.
Ese externo es lo que llamamos un CONTENEDOR de inversión de control (IoC).

Donde meteríamos el flujo del programa en JAVA: en la función mainUna app Spring, DA IGUAL LA APP QUE SEA (SERVICIO WEB, APP DE CONSOLA, UNA APP DE ESCRITORIO), en su función main solo tiene una triste linea de código!
    Spring: Ejecuta tu mi aplicación, ponle tu el flujo!

```java
public static void main(String[] args) {
    SpringApplication.run(MiAplicacion.class, args); // Inversión de control!
}
```

Y esa es la que llamais MAGIA DE SPRING,  que es otra forma de decir: QUE NO TENGO NI PUÑETERA IDEA DE CUAL ES EL FLUJOQUE SPRING METE A MI APP.
Si conociera el flujo que Spring mete a mi aplicación, no habría magia!

Lo primero que necesitamos conocer es cuál es el flujo que Spring mete a nuestra aplicación... y este cambia de tipo de app a tipo de app.

Por cierto.... que hemos hecho en 1?
Defino los requisitos... con qué tipo de lenguaje/paradigma? Declarativo!

Y es como hablaremos con Spring.
Le digo lo que quiero tener en mi app.
Spring MONTA EL FLUJO de mi app.

Por cierto... Spring lo que monta es el FLUJO! de mi app.
Al hacerlo, una parte de su trabajo será DECIDIR qué componentes CONCRETOS (implementaciones) debe usar en cada cas, y pasarlos a quien corresponda (a quién los necesite, a quién los pida!).
el `new SuministradorDeDiccionariosDesdeFicheros("ruta/a/los/ficheros")` esto sigue existiendo . ES JAVA!
Pero lo crea Spring, no yo.

Y si el día de mñana cambio el suministrador de diccionarios a otro tipo (por ejemplo, uno que obtenga los diccionarios de una base de datos en lugar de ficheros), no tendré que tocar el código de mi aplicación. Spring se encargará de crear la instancia correcta y pasarla a quien la necesite. 
Spring cambiará la linea:

```java
//SuministradorDeDiccionarios miSuministrador = new SuministradorDeDiccionariosDesdeFicheros("ruta/a/los/ficheros");
SuministradorDeDiccionarios miSuministrador = new SuministradorDeDiccionariosDesdeBBDD("conf. de la bbdd");
```
Pero esto no lo hago yo!

- Framework para ayudarme a crear Componentes desacoplados haciendo uso intensivo del patrón de inyección de dependencias y, gracias a que al ser un contenedor de inversión de control (y por ende impner el flujo de mi app), puede como parte de ese flujo crear las instancias necesarias y pasarlas a los componentes que las requieran.
- Puede montar apps de escritorio, de web y de microservicios, de consola, etls...
- Yo podré decirle como quiero que sea el procedimiento de cración de instancias: Si quiero solo una instancia de un componente durante todo el flujo de ejecución de mi app (COMO SI FUERA UN SINGLETON!!!), pero puedo decirle también que cada vez que se pida una instancia se cree una nueva.
- Me ayuda mucho a hacer uso de ciertos patrones:
  -  Inyección de dependencias (DI)
  -  Proxy
      ^
  -  AOP (Aspect Oriented Programming)   APIRest -> Advice (Gestión centralizada de errores)
  -  ...

## Principio SoC: Separation of Concerns (NO ES Separación de Responsabilidades, es SEPARACION DE PREOCUPACIONES!)
Cuando estoy montando una cosa, me centro en ella... luego miraré otras.
Y curiosamente si aplico esto, una de las consecuencias que tendremos de beneficio extra es BAJAR EL NIVEL DE ACOPLAMIENTO ENTRE COMPONENTES.

---

# NOTA: Librería vs Framework?

Un framwork no es solo un conjunto de librerías... 
Las librerías aportan funcionalidades específicas que puedes usar cuando las necesitas.
Un fraework, además, IMPONE UNA FORMA DE TRABAJO.

Cuando uso una librería, independiente (sin ir atada a un frramework) YO DECIDO cómo y cuando integrarla en mi código.

Una librería para generar informes en PDF.
Cuando necesito un informe, la llamo, le paso los 4 datos que necesita y me devuelve el PDF generado.
Limpio! puro INPUT/OUTPUT!

Con un framework la cosa cambia.. Por supuesto me da librerías, pero NO USO LIBREMENTE esas librerías... Estoy atado a una forma de trabajo. Mi códig se contstruye ALREDEDOR DEL FRAMEWORK, siguiendo sus directrices (que pueden ser variadas: Arquitectura, Ciclo de vida de los componentes, Patrones, etc.). Muchos frameworks además vienen con sus propias herramientas:
- Angular: ng (cliente de Angular)
- Spring: spring (plugins de maven)

En JAVA Hay muchos frameworks.. De hecho no necesariamente son excluyentes entre si. Nosotros vamos a usar un par de ellos:
- Framework de Spring
- JUnit (framework de pruebas unitarias)

---

# Empezamos con Spring...

## Como le digo yo a Spring qué componentes necesito que me suministre para trabajar con ellos en una clase?

2 opciones

### Opción 1: a través de una aotacion @Autowired... y que a ía de hoy está totalmente desaconsejada (en la mayor parte de casos)!

```java

public interface MiComponente {
    void hacerAlgo();
}

import org.springframework.beans.factory.annotation.Autowired;
public class MiClase {
    @Autowired
    private MiComponente miComponente;

    public MiClase(){
        // miComponente.hacerAlgo(); // Puedo escribir esta línea? Puedo hacer uso del miComponente dentro del constructor? NO
        // En este momento miComponente tiene valor asignado? NO.. Cuando se le asigna? Cuando lo asigna SPRING?????
    }

    public void miFuncion() {
        miComponente.hacerAlgo();
    }

}
```

Ese es el código que yo voy a escribir... pero Spring tiene que escribir el suyo:
```java
MiComponente miComponente = new UnaClaseQueImplementeMiComponente();
MiClase miClase = new MiClase(); // Ejecuto el constructor
miClase.miComponente = miComponente; // Y cuando acaba de ejecutarse el constructor es cuando INYECTA el componente.
```
Pero... ese código se puede escribir en JAVA? NO! No compila!
La propiedad miComponente dentro de MiClase es privada, por lo que Spring no puee acceder a ella directamente desde fuera de la clase.
PERO DE HECHO SPRING SI ACCEDE! Esa es la sintaxis que usamos... REAL .. y funciona!
EIN?!?! Qué ha pasado?
Falta matizar una cosita:
> La propiedad miComponente dentro de MiClase es privada, por lo que Spring no puede acceder a ella directamente desde fuera de la clase usando formas DECENTES! Usa formas INDECENTES! REFLEXION! (java.lang.reflexion -> Acceso/Manejo de datos y objetos directamente sobre memoria RAM saltándose las restricciones de visibilidad). Es un potencial problema de seguridad importante.. y además es lento.

Pero hay otra cosita.

Estos 2 motivos juntos hacen que ESTA FORMA ESTÉ (salvo casos muy epeciales) TOTALMENTE DESACONSEJADA.

NOTA: IMPORTANTE... Cuándo funciona esto? Siempre? NO
- Solo funcionaría si SPRING es quien crea la instancia de MiClase... si la creo yo a mano: new MiClase(), entonces la inyección no ocurrirá y miComponente seguirá siendo null. 
  > Cómo le pido a Spring eso, que cree la instancia de MiClase? YA VEREMOS: SoC (ahora no nos importa)
- Y solo funcionará si SPRING es quien crea la instancia de MiComponente. Si no es Spring quien crea la instancia de MiComponente, entonces la inyección no ocurrirá y tendré una EXCEPTION! Ni arranca la app.
  > Cómo le pido a Spring eso, que cree la instancia de MiComponente? YA VEREMOS: SoC (ahora no nos importa)

### Opción 2: Simplemente escribiendo esos datos como argmentos en una función que los necesite


```java

public interface MiComponente {
    void hacerAlgo();
}

import org.springframework.beans.factory.annotation.Autowired;
public class MiClase {

    public MiClase(){}

    public void miFuncion(MiComponente miComponente) { //Sin anotaciones, ni cosas raras!
        miComponente.hacerAlgo();
    }

}
```

Spring :
```java
MiComponente miComponente = new UnaClaseQueImplementeMiComponente();
MiClase miClase = new MiClase();
miClase.miFuncion(miComponente);
```

NOTA: IMPORTANTE... Cuándo funciona esto? Siempre? NO
- Solo funcionaría si SPRING es quien crea la instancia de MiClase... si la creo yo a mano: new MiClase(), entonces la inyección no ocurrirá y miComponente seguirá siendo null. 
  > Cómo le pido a Spring eso, que cree la instancia de MiClase? YA VEREMOS: SoC (ahora no nos importa)
- Y solo funcionará si SPRING es quien crea la instancia de MiComponente. Si no es Spring quien crea la instancia de MiComponente, entonces la inyección no ocurrirá y tendré una EXCEPTION! Ni arranca la app.
  > Cómo le pido a Spring eso, que cree la instancia de MiComponente? YA VEREMOS: SoC (ahora no nos importa)
- y solo funcionará cuando SPRING sea quien llame a miFuncion. Si soy quien la llama directamente, tendré que pasar yo el dato!
  > Y Cómo le digo a Spring qué debe ejecutar miFunción? YA VEREMOS: SoC (ahora no nos importa)

Estas son las 2 formas ... NO HAY MAS!

Aunque.. hay una cosita.
Si spring crea la instancia, eso significa que el constructor está siendo ejecutado por Spring... Y el constructor no es sino una función más!


```java

public interface MiComponente {
    void hacerAlgo();
}

public class MiClase {
    private MiComponente miComponente;
    
    public MiClase(MiComponente miComponente){
        this.miComponente = miComponente;
        miComponente.hacerAlgo(); // Puedo usar el componente ya inyectado dentro del constructor
    }

    public void miFuncion() {
        miComponente.hacerAlgo();
    }

}
```

Pero esto no es sino el caso 2, aplicado a la función constructora!
Y esto es lo más habitual.. aunque NO SIEMPRE lo hacemos en constructor.

NOTA: ESTO FUNCIONARÁ SOLO SI:
- Spring es quien crea la instancia de MiClase, para poder inyectarle el MiComponente en el constructor.
- Spring es quien crea la instancia de MiComponente, para poder pasárselo al constructor de MiClase.
En este caso (OPCION 2... sea la función constructora o no), Spring no necesita hacer GUARRADAS para meter el dato (rflexion)... simplemente lo pasa como argumento, igual que haría yo.

Además, frente a la opción 1, tiene otra ventaja: El dato lo tengo ya disponible en el constructor... para poder usarlo ahí!





## Como le digo yo a Spring qué debe entregar cuando alguien pida un componente?

```java
public interface SuministradorDeDiccionarios {
    boolean tienesDiccionario(String idioma);
    Optional<Diccionario> getDiccionario(String idioma);
}

public class SuministradorDeDiccionariosDesdeFichero implements SuministradorDeDiccionarios {
    // BIEN IMPLMENTADITO
}
public class LogicaAppImpl implements LogicaApp {
    private final SuministradorDeDiccionarios suministrador;

    public LogicaAppImpl(SuministradorDeDiccionarios suministrador) {
        this.suministrador = suministrador;
    }

    public void procesarPeticion(String palabra, String idioma) {}
}

```

Cómo hago que Spring, cuando LogicaAppImpl pida en su constructor una instancia de SuministradorDeDiccionarios, le entregue una instancia de SuministradorDeDiccionariosDesdeFichero?
```java
SuministradorDeDiccionarios suministrador = new SuministradorDeDiccionariosDesdeFichero(); // Que cree la instancia de esto
LogicaApp logica = new LogicaAppImpl(suministrador); // Y que sea esa instancia la que inyecte!
```

2 opciones!
## Opción 1: Usar la anotación @Component o una derivada!

```java
public interface SuministradorDeDiccionarios {
    boolean tienesDiccionario(String idioma);
    Optional<Diccionario> getDiccionario(String idioma);
}

import org.springframework.stereotype.Component;
@Component
public class SuministradorDeDiccionariosDesdeFichero implements SuministradorDeDiccionarios {
    // BIEN IMPLMENTADITO
}

public class LogicaAppImpl implements LogicaApp {
    private final SuministradorDeDiccionarios suministrador;

    public LogicaAppImpl(SuministradorDeDiccionarios suministrador) {
        this.suministrador = suministrador;
    }

    public void procesarPeticion(String palabra, String idioma) {}
}

```
Qué hace la anotación @Component?
Le dice a Spring: OYE SPRING, cuando alguien te pida una instancia de un:
- SuministradorDeDiccionarios
- o SuministradorDeDiccionariosDesdeFichero
le entregas una instancia de esta clase.. que tú crearás!

Realmente lo que le digo es otra cosa: QUIERO QUE ESTA CLASE SEA UN COMPONENTE QUE TU GESTIONES DE MI APLICACIÓN (lenguaje DECLARATIVO).
Otra cosa es lo que hará Spring entocnes (IMPERATIVO) que es lo que he contado arriba.

NOTA: ESTO SOLO FUNCIONARÁ SI?
- Spring ha leido esa clase... Si Spring no ha leido esa clase.. no ha tenido oportunidad de saber que tenía la anotación @Component... NO HACE MAGIA!
- Antiguamente se hacía en ficheros XML.. hoy en día no... lo que necesito es indicarle a Spring que debe escanear esa clase... o el paquete donde esta esa clase... o el paquete y los subpaquetes de mi app... 
- Eso lo decimos a nivel de la aplicación, con otra anotación:
     @ComponentScan(basePackages = "com.miapp.paquete")
  O usando una anotación que extienda @ComponentScan, como por ejemplo @SpringBootApplication.

  ```java
  package com.miapp.paquete;
  import org.springframework.boot.SpringApplication;
  import org.springframework.boot.autoconfigure.SpringBootApplication;

  @SpringBootApplication //Esta clase es una app ejecutable. Y antes de ejecuatrla debes escanear todas als clases del paquete y subpaquetes com.miapp.paquete en busca de componentes anotados con @Component - o derivada-
  @ComponentScan(basePackages = "com.miapp2.paquete") //Y además quiero que Spring escanee también las clases del paquete com.miapp2.paquete y sus subpaquetes en busca de componentes anotados con @Component - o derivada-
  public class MiAplicacion {
      public static void main(String[] args) {
          SpringApplication.run(MiAplicacion.class, args);
      }
  }
  ```

NOTA 2:

```java

public interface SuministradorDeDiccionarios {
    boolean tienesDiccionario(String idioma);
    Optional<Diccionario> getDiccionario(String idioma);
}

import org.springframework.stereotype.Component;
@Component
public class SuministradorDeDiccionariosDesdeFichero implements SuministradorDeDiccionarios {
    // BIEN IMPLMENTADITO
}

import org.springframework.stereotype.Component;
@Component
public class SuministradorDeDiccionariosDesdeBBDD implements SuministradorDeDiccionarios {
    // BIEN IMPLMENTADITO
}

public class LogicaAppImpl implements LogicaApp {
    private final SuministradorDeDiccionarios suministrador;

    public LogicaAppImpl(SuministradorDeDiccionarios suministrador) {
        this.suministrador = suministrador;
    }

    public void procesarPeticion(String palabra, String idioma) {}
}

```
Qué hace Spring aquí?
Me manda a freir monas! EXCEPTION AL ARRANQUE DE LA APP!
Aclarate tio! Yo teninyecto lo que me pidas... pero no tomo decisiones por tí!

Opciones:
- Anotación @Primary: Indica a Spring cuál de los beans que implementan la misma interfaz debe ser el preferido cuando hay múltiples candidatos. 
```java

import org.springframework.stereotype.Component;
@Component
@Primary

public class SuministradorDeDiccionariosDesdeBBDD implements SuministradorDeDiccionarios {
    // BIEN IMPLMENTADITO
}
```

ESTO ES UNA GUARRADA ! que solo se usa al definir PRUEBAS!

- Más decente: Con la anotación @Qualifier puedes indicar SUBTIPOS

```java

public interface SuministradorDeDiccionarios {
    boolean tienesDiccionario(String idioma);
    Optional<Diccionario> getDiccionario(String idioma);
}

import org.springframework.stereotype.Component;
@Component
@Qualifier("no-cache")
public class SuministradorDeDiccionariosDesdeFichero implements SuministradorDeDiccionarios {
    // BIEN IMPLMENTADITO
}

import org.springframework.stereotype.Component;
@Component
@Qualifier("cache")
public class SuministradorDeDiccionariosDesdeBBDD implements SuministradorDeDiccionarios {
    // BIEN IMPLMENTADITO
}

public class LogicaAppImpl implements LogicaApp {
    private final SuministradorDeDiccionarios suministrador;

    public LogicaAppImpl(@Qualifier("cache") SuministradorDeDiccionarios suministrador) {
        this.suministrador = suministrador;
    }

    public void procesarPeticion(String palabra, String idioma) {}
}

```
Esto es GUAY!

- Opción3: Puede que no necesite una implementación... sin varias:

```java

public interface SuministradorDeDiccionarios {
    boolean tienesDiccionario(String idioma);
    Optional<Diccionario> getDiccionario(String idioma);
}

import org.springframework.stereotype.Component;
@Component
public class SuministradorDeDiccionariosDesdeFichero implements SuministradorDeDiccionarios {
    // BIEN IMPLMENTADITO
}

import org.springframework.stereotype.Component;
@Component
public class SuministradorDeDiccionariosDesdeBBDD implements SuministradorDeDiccionarios {
    // BIEN IMPLMENTADITO
}

public class LogicaAppImpl implements LogicaApp {
    private final List<SuministradorDeDiccionarios> suministradores;

    public LogicaAppImpl(List<SuministradorDeDiccionarios> suministradores) {
        this.suministradores = suministradores;
    }

    public void procesarPeticion(String palabra, String idioma) {}
}

```
ESTO SI FUNCIONA! Sin nada especial!

NOTA: ESTO SOLO FUNCIONARÁ SI? LE HE PUESTO LA ANOTACION @Component a la clase!
Y la pregunta es: SIEMPRE PUEDO PONER ESA ANOTACION en la clase? NO.. solo si es mia!
Si la clase es mia, le pondré las anotaciones que me vengan en gana!
Y si no es mía? Que es de una librería de terceros?
Puedo entrar yo en las clases a meterle las anotaciones?NO EVIDENTEMENTE NO!

Entonces?
- SI ESTA OPCION ME VALE! PARO AQUI: ES LA OPCION! SIEMPRE QUE PUEDA PONER LA ANOTACION @Component lo tengo hecho.
Caso que no pueda:

## Opción 2: Usar la anotación @Bean dentro de una clase marcada con @Configuration

Imaginemos que SuministradorDeDiccionariosDesdeBBDD es una clase de una librería de terceros y no puedo ponerle la anotación @Component.

```java
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class ConfiguracionDeSuministradores {
    @Bean
    public SuministradorDeDiccionarios suministradorDeDiccionariosDesdeBBDD() {
        return new SuministradorDeDiccionariosDesdeBBDD();
    }
}
```
@Configuration
Spring, esta clase también debes de crear instancias de ella, como si fuera un @Component.
Pero en cuanto crees la instancia, vas a llamar a todas las funciones internas marcadas con la 
anotación @Bean y guardas lo que te devuelvan (instancias de objetos).

@Bean
Si alguien te pide una instancia dl mismo tipo de objeto que devuelve la función marcada con@Bean, inyecta / suministra esa instancia que has obtenido al llamar a la función.

Spring escribe:
```java
ConfiguracionDeSuministradores config = new ConfiguracionDeSuministradores();
SuministradorDeDiccionarios miSuministrador = config.suministradorDeDiccionariosDesdeBBDD();
// Ese miSuministrador lo guarda... y si alguien más adelante pide una instancia del mismo tipo, le suministra esta misma instancia.
```

La funcion la podría haber llamado como quisiera : NO ES RELEVANTE:



```java
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class ConfiguracionDeSuministradores {
    @Bean
    @Qualifier("cache")
    public SuministradorDeDiccionarios yoTeDigoTrigoPorNoDecirteRodrigo() {
        return new SuministradorDeDiccionariosDesdeBBDD();
    }
}
```

NOTA: 
Esto solo funcionará si: Spring ha leído esta clase de configuración y ha podido ver que tiene la anotación @Configuration.
Tendré que meter esta clase en un paquete que Spring escanee para poder detectar la anotación @Configuration y procesarla correctamente.
Igual que los @Component, Spring necesita poder detectar la anotación @Configuration para procesarla correctamente.

NOTA 2:
@Bean admite las mismas anotaciones secundarias que @Component:
- @Primary
- @Qualifier("nombreDelBean")

---

Hay subanotaciones adicionales que puedo poner a los @Bean y a los @Component... Entre ellas descata una: @Scope

@Scope("singleton") Creas una instancia única que se entrega a cualquiera que pidauna instancia miesntras la app está viva.
@Scope("prototype") Creas una nueva instancia nueva cada vez que alguien pide una instancia 
@Scope("request")   Creas una instancia nueva para cada solicitud HTTP realizda por un cliente, mientras esa solicitud http se está procesando.
                    Evidentemente esto solo funciona cuando monto una app WEB (que reciba solicitudes HTTP).

Lo más habitual es usar @Scope("singleton"), que ADEMAS es el comportamiento por defecto en Spring (osea que eso no lo escribimos nunca).


  > Cómo le pido a Spring eso, que cree la instancia de MiComponente? YA VEREMOS: SoC (ahora no nos importa)
    Marcándola con @Component o con @Configuration y Spring la esceanee, Spring crea una instancia de esa clase.
  > Y Cómo le digo a Spring qué debe ejecutar miFunción? YA VEREMOS: SoC (ahora no nos importa)
    Poniéndole la anotación @Bean dentro de una clase marcada con @Configuration.
    Y habrá más escenarios! de los que ya hablaremos!

---

NOTA FINAL:

Hay muchas anotaciones derivadas de @Component.
Algunas solo ofrecen valor SEMANTICO apra el desarrollador.
  @Service    Indice que esta clase contiene LOGICA DE NEGOCIO. A Spring se la trae al peiro... Para el humano que lo lea entiende el objetivo de la clase
Otras ofrecen funcionalidad adicionales.
  @HttpRestController   Indica que esta clase es un controlador REST en una aplicación web. 
  Eso en si, es información UTIL para alguien (HUMANO) que lea el código.
  Pero además, Spring la tratará de forma especial... Configurará un servidor de aplicaciones JAVA para que cuando reciba peticiones http las derive a los métodos adecuados de esa clase.
    HAY LOGICA ADICIONAL que Spring ejecutará como parte del FLUJO de la app que estamos montando.


Hay muchas:
  @Repository   Indica que esta clase es un componente de acceso a datos. Spring la detecta y la trata de manera especial para manejar excepciones de persistencia.
  @Controller   Indica que esta clase es un controlador en una aplicación web. Spring la detecta y la trata de manera especial para manejar solicitudes HTTP y devolver vistas.
  @Advice
Librerías especificas dan anotaciones específicas:

SpringBatch (para etls):
  @ItemReader   Indica que este componente se encargará de leer los datos de entrada para un job de Spring Batch.
  @ItemProcessor   Indica que este componente se encargará de procesar los datos leídos antes de pasarlos al writer.
  @ItemWriter   Indica que este componente se encargará de escribir los datos procesados en el destino correspondiente.

