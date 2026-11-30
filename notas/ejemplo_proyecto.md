> App de consola que me permita buscar palabras (con sus significados) de un idioma, a través de una terminal.

# Casos de uso:

## Caso 1: Buscar una palabra que existe en el diccionario de un idioma
    $ buscarPalabra melón ES
    La palabra melón existe en el diccionario de Español.
    Sus significados son:
    - Fruto grande, redondeado y de pulpa jugosa, generalmente con cáscara verde o amarilla.
    - Persona con pocas luces: ERES UN MELÓN!!

## Caso 2: Buscar una palabra que no existe en el diccionario de un idioma
    $ buscarPalabra melón EN
    La palabra melón no existe en el diccionario de Inglés.

## Caso 3: Buscar una palabra en un idioma no soportado (del que no hay diccionario)
    $ buscarPalabra melón ELF
    No tenemos diccionario para el idioma ÉLFICO.

## Caso 4: Llamada incorrecta 
    $ buscarPalabra
    Uso incorrecto del comando. Debes proporcionar una palabra y un código de idioma.
    Ejemplo.
        $ buscarPalabra melón ES

---

# Cuántos proyectos monto para este sistema?
          pom.xml
          repos de git

- 1  IIIIIII LO QUE NOS GUSTAN LOS PUTO MONOLITOS! Hace 20 años posiblemente lo habría montado así.
- No nos van a salir menos de 8-10 proyectos para este sistema. Que facilmente se podrían ir a 50!

Esto es lo que me garantiza que SALDRÁ MUCHO MAS BARATO! y será más mantenible!

Vamos a huir del monolito.. que ya sabemos que no dan buen resultado.

De donde salen esos proyectos?
> Dónde guardamos las palabras/disccionarios/significados? Hay muchas opciones: BBDD/Ficheros.
> Y si cambio de decisión más adelante, eso debería impactar en la forma en la que se presentan los datos por consola al usuario? NO
> Y entonces, porque JUNTARLOS? Si son cosas independientes!
> De hecho : Representación por pantalla: FRONTAL!
> Y la gestión de diccionarios : BACKEND!
>
> Es más... Y si mañana quiero que mi app de consola, pase a ser una app desktop, debería cambiar por ello la forma en la que gestiono las palabras/diccionarios/idiomas? NO

Pues ya tenemos:
- Gestion de diccionarios y palabras y significados
- Interacción con el usuario
- Lógica de la app.
    - Coger los datos que suministra un usuario 
    - Validar que los datos son correctos
    - Obtener un diccionario del idioma correspondiente
    - Si no tiene el diccionario, informar al usuario
    - Si lo tengo:
      - Miro si la palabra existe en el diccionario
        - Si existe, devuelvo sus significados al usuario
        - Si no existe, informo al usuario que la palabra no está en el diccionario
    - Y chao pescao!

Y hay más cosas!
- Una cosa es cómo gestiono/PERSISTO los datos (palabras, diccionarios, significados): En ficheros, BBDD....
- Otra cosa es COMO LO USO!

> Ejemplo: 
    - Si buscan:
        $ buscarPalabra MELÓN ES
      Qué debe contestar el sistema? porque la BBDD contiene melón!
        $ buscarPalabra Melon ES

Cuántos bloques/componentes tenemos identificados?
- Gestión de diccionarios y palabras    | BACKEND
- Lógica de la aplicación               | BACKEND
- Interacción con el usuario            | FRONTAL

Que son? 6
- Cuando tengo componentes independientes, necesito COMUNICARLOS ENTRE SI.. y cuando comunico componentes he de definir UNA API DE COMUNICACION: CONTRATO!
Que no tiene porqué ser API REST! Ni siquiera un API WEB!.. En JAVA creamos APIs (interfaces, clases de tipo DTO)

- gestion-de-diccionarios-api                           v1.0.0
  - gestion-de-diccionarios-impl-bbdd                   v1.0.0 -> v1.0.1
  - gestion-de-diccionarios-impl-ficheros                 
- logica-aplicacion-api                                 v1.0.0
  - logica-aplicacion-impl                              v1.0.0
- interaccion-usuario-api                               v1.0.0
  - interaccion-usuario-impl-consola                    v1.0.0
  - interaccion-usuario-impl-desktop
  - ...
- diccionario-espanol                                   v1.0.0 -> v1.0.1 -> v1.1.0

Esto... y ... LOS DICCIONARIOS?
- diccionario de español? Si cambia, cambia algo de lo de arriba? NO TENDRIA POR QUE!
Es decir, puedo sacar una nueva VERSION del diccionario de español? con más palabras y ejemplos y alguna errate en las definiciones que haya corregido? SI.. y esto implicaría modificar algo de lo de arriba? NO DEBERIA.

Quién es el garante de las versiones? Mi herramienta de control de código fuente: GIT/SUBVERSION...
Entonces, por qué poner todo en un repo de git, si cada uno de esos componentes debe tener su propio CONTROL DE VERSIONES!

Eso si.. en producción que tengo desplegado? Qué conjunto de componentes? Qué aplciación? Qué ensamblado?
ESTO ES SI, esta configuración, es otro componente! EL COMPONENTE APLICACION! Que lleva la configuración del sistema.

    app-consola-bbdd-palabras                                 v1.0.0       -> v1.1.0
      - gestion-de-diccionarios-api                           v1.0.0
        - gestion-de-diccionarios-impl-bbdd                   v1.0.1       -> v1.1.0 
      - logica-aplicacion-api                                 v1.0.0
        - logica-aplicacion-impl                              v1.0.0
      - interaccion-usuario-api                               v1.0.0
        - interaccion-usuario-impl-consola                    v1.0.0
      - diccionario-espanol                                   v1.1.0       -> v1.2.0




## gestion-de-diccionarios-api                           v1.0.0

```java
package com.curso.diccionarios.api
public interface Diccionario{
    String getIdioma();
    boolean existe(String palabra);
    Optional<List<String>> getSignificados(String palabra);
        // Esta función es un desastre... Por qué? Porque NADIE de los que estaís aquí podeís decirme como comunicarme con ella!
        // Esta función se está CAGANDO en uno de los principios SOLID: PPO de Sustitución de Liskov
}

public interface SuministradorDeDiccionarios {
    List<String> getIdiomasDisponibles();
    boolean tienesDiccionarioDe(String idioma);
    Optional<Diccionario> getDiccionarioDe(String idioma);
}

```

## gestion-de-diccionarios-impl-ficheros

```java
package com.curso.diccionarios.impl.ficheros;

import com.curso.diccionarios.api.Diccionario;
import com.curso.diccionarios.api.SuministradorDeDiccionarios;

public class DiccionarioFicheros implements Diccionario {
        // Lo que sea.. bien escito. GUAY NOS HA QUEDADO!
}
public class SuministradorDeDiccionariosFicheros implements SuministradorDeDiccionarios {
    public SuministradorDeDiccionariosFicheros(String carpetaDeLosFicherosDeDiccionarios){}
    // Lo que sea.. bien escito. GUAY NOS HA QUEDADO!
}
```

## logica-aplicacion-api

```java
package com.curso.logica.aplicacion.api;

import com.curso.diccionarios.api.Diccionario;

public interface LogicaApp {
    void procesarPeticion(String palabra, String idioma);
}
```

## logica-aplicacion-impl

```java
package com.curso.logica.aplicacion.impl;

import com.curso.logica.aplicacion.api.LogicaApp;   
import com.curso.diccionarios.api.SuministradorDeDiccionarios;
import com.curso.diccionarios.api.Diccionario;
//import com.curso.diccionarios.impl.ficheros.SuministradorDeDiccionariosFicheros; 
                // YA ACABAMOS DE METER EL MAL EN EL SISTEMA.
                // ESTA APP ESTA MUERTA!
                // PURO ACOPLAMIENTO
                // Si el día de mañana cambio el suministrador de ficheros por suministrador a bbdd, tengo que venir a esta clase a tocar codigo???
                /// EIN?? A esta y aotras 5000 de mi proyetco sonde se use el suministrador de diccionarios voy a tener que tocar codigo???
                /// Y no queda ahí... la nueva quizás necesite otros datos en el constructor:
                /// ruta/a/los/ficheros -> Conexión a BBDB
                /// El código cambiará un montón.. y esto tiene otra derivada. SI EL CODIGO CAMBIA, que necesito hacer? PRUEBAS!!
                /// En una semana seguro que lo saco! = MONOLITO DE MIERDA!
                /// Hemos buscado formas de NO CAGARNOS en el principio de INVERSION DE LA DEPENDENCIA!
                /// Un componente de alto nivel de un sistema no debe depender de implementaciones concretas de componentes de bajo nivel

                ///     LogicaAppImpl -> SuministradorDeDiccionariosFicheros
                ///                   ^^
                ///              DEPENDENCIA (import)
                /// El ppo de INVERSION de la dependencia lo que me dice es que le de la vuelta a esa fecla! QUE LA INVIERTA!!
                /// Que a una clase no le lleguen flechas... Que de una clase SOLO SALGAN FLECHAS

                ///     LogicaAppImpl -> SuministradorDeDiccionarios <- SuministradorDeDiccionariosFicheros
                /// Ambos deben depender de abstracciones (interfaces).

                /// A lo largo de los años hemos buscado formas de resolver esto...
                /// PATRON SINGLETON. Cuela si solo quiero una instancia.
                /// PATRON FACTORIA
                /// La que lo ha petado, y la que usamos hoy en día es: PATRON DE INYECCION DE DEPENDENCIAS
                /// Este patron, además ayuda a respetar otro principio... de los más importantes: SoC (Separation of Concerns)

public class LogicaAppImpl implements LogicaApp {

    public void procesarPeticion(String palabra, String idioma, SuministradorDeDiccionarios miSuministrador, InterfazDeUsuario interfazDeUsuario) { // Inyección de dependencia
        //SuministradorDeDiccionariosFicheros miSuministrador = new SuministradorDeDiccionariosFicheros("ruta/a/los/ficheros");
        //SuministradorDeDiccionarios miSuministrador = SuministradorDeDiccionariosSingleton.getInstance();
        //SuministradorDeDiccionarios miSuministrador = SuministradorDeDiccionariosFactory.getInstance("Con estas características");
        if(miSuministrador.tienesDiccionarioDe(idioma)) {
            Optional<Diccionario> potencialDiccionario = miSuministrador.getDiccionarioDe(idioma);
            if(potencialDiccionario.isPresent()) {
                // Procesar la palabra con el diccionario
                // Lo saco de la caja:
                Diccionario miDiccionario = potencialDiccionario.get();
                if(miDiccionario.tienePalabra(palabra)) {
                    interfazDeUsuario.mostrarPalabraEncontrada(palabra, idioma);
                    Optional<List<String>> potencialesSignificados = miDiccionario.getSignificados(palabra);
                    if(potencialesSignificados.isPresent()) {
                        interfazDeUsuario.mostrarSignificados(palabra, idioma, potencialesSignificados.get());
                    } else {
                        // BUG/ TROLEADA: La palabra existe supuestamente, pero cuando pido los significados no me los da!
                        interfazDeUsuario.mostrarErrorGenerico("No se pudieron obtener los significados de la palabra " + palabra + " en el idioma " + idioma + ". Contacta con soporte.");
                    }
                }else{
                    interfazDeUsuario.mostrarPalabraNoEncontrada(palabra, idioma);
                }
            } else { // .isEmpty()
                // Manejar el caso en que no se pueda obtener el diccionario
                // BUG! TROLEADA! Se sopone que si tenía el diccionario y cuando lo pido no me lo da!
                interfazDeUsuario.mostrarErrorGenerico("No se pudo obtener el diccionario para el idioma " + idioma+". Contacta con soporte.");
                System.exit(104);
            }
        } else {
            // Manejar el caso en que no exista diccionario para el idioma
            interfazDeUsuario.mostrarIdiomaNoSoportado(idioma);
        }
    }
}
```

## Componente aplicación
```java

public class SuministradorDeDiccionariosFactory {
    public static SuministradorDeDiccionarios crearDesdeFicheros(String[] args) {       // Esta clase SOLO EXISTE para determinar el componente concreto a usar
        return new SuministradorDeDiccionariosDesdeFicheros(args);
    }
} // Esto en Spring son los BEANS!
public class InterfazDeUsuarioFactory {
    public static InterfazDeUsuario crearDeConsola() { // Esta clase SOLO EXISTE para determinar el componente concreto a usar
        return new InterfazDeUsuarioDeConsola();
    }
}
public class Aplicacion {
    public Aplicacion(SuministradorDeDiccionarios miSuministrador, InterfazDeUsuario interfazDeUsuario) {
        this.miSuministrador = miSuministrador;
        this.interfazDeUsuario = interfazDeUsuario;
    }

    public static void main(String[] args) {
        // ES EL UNICO SITIO DONDE DIRE COMPONENTES CONCRETOS!
        SuministradorDeDiccionarios miSuministrador = SuministradorDeDiccionariosFactory.crearDesdeFicheros(args);
        InterfazDeUsuario interfazDeUsuario = InterfazDeUsuarioFactory.crearDeConsola();
        Aplicacion app = new Aplicacion(miSuministrador, interfazDeUsuario);
        app.ejecutar();
    }
    public void ejecutar() {
        // Llamará a la lógica de procesar petición.
    }
}

```


Comunicarme es:
- Que le paso?          Un String... la palabra
- Qué me devuelve?      NPI
    - Si le paso la palabra "melón"? Una lista con sus significados:
        - Fruta de pulpa dulce y jugosa
        - Persona con pocas luces: MELÓN!
    - Si le paso la palabra "archilococo"?
      - Lista vacía
      - null
      - RuntimeException!
      Como lo averiguo? Miro documentación... Miro código... prueba y error... Año 2026?!!!! EN SERIO??!?!?!?

      Desde Java 1.8 se considera muy mala práctica que una función devuelva null. NO LO HACEMOS.
      Y otro problema Una lista vacía. me invita a pensar que la función ha hecho BIEN su trabajo..
      Y NO LO HA HECHO.
      La función tiene que devolver los significados. Y SI LA PALABRA NO EXISTE NO PUEDE DEVOLVER LO MISMO QUE SI EXISTE...
      No ha hecho lo mismo. Me debe informar RAPIDO DE QUE NO HA PODIDO HACER SU TRABAJO.
      Un Optional es como una caja.. puede ir relleno o no .isEmpty() o .isPresent()... Y si viene relleno: .get()
      Los Optional no sirven para evitar NullPointerException. Sirve para cerrar el contrato!
      Si no, implementaciones diferentes podrían tener comportamientos diferentes:
      - La impl a BBDD podría devolver null
      - Y la impl a ficheros podría devolver una lista vacía
      Y al cambiar de una impl a otra, el sistema haría RAROS! Comportamientos inesperados, errores difíciles de rastrear...
      Eso dice Liskov:
      "Si S es un subtipo de T, los objetos de tipo T en un programa pueden ser reemplazados por objetos de tipo S sin alterar las propiedades deseables del programa (corrección, tarea realizada, etc.)"
      En nuestro caso: todas las implementaciones de Diccionario deben comportarse de la misma manera respecto a la existencia o no de una palabra.


> Fabricación de bicicletas

Yo soy DECATHLON: BTWIN!

- Ruedas                BTWIN, MICHELIN 
- Cuadro
- Sillín
- Sistema de frenos     SHIMANO

Y una Bici que monte: BTWIN ZX-1987/2... va atada a un modelo de ruedas concreto? NO DEBERIA... VAYA MIERDA DE BICICLETA..
Cuando necesite cambiar las ruedas (porque se desgastarán.. por que una BICI por definición es un sistema sujeto a mantenimientos)... tendría que poner el mismo modelo de RUEDAS.

Entonces... asociado a la Bici BTWIN ZX-1987/2 qué tengo qué me dicen referente a las ruedas? UNA ESPECIFICACION!
- Esta bici necesita una rueda de :
  - Rueda de 26 pulgadas, de diámetro
  - Grosor: 2.0 pulgadas
  - Cubierta: Montaña
  - ...

Y yo podré (o ellos) poner cualquier rueda (modelo) que cumpla con esa especificación (API!)
Y con el sistema de frenos?
Y con el sillín? MISMA MIERDA!

Eso si.. una BICICLETA se monta con especificaciones? O... una bicicleta sae monta con componentes REALES/FISICOS! (APLICACION)

La APP se conta con IMPLEMENTACIONES de componentes.
Pero esos componentes deben atender a ESPECIFICACIONES (APIS) para que pueda cmabiar uno por otro sin problema.

---

# VERSIONADO DE SOFTWARE. 

Habitualmente usamos el versionado SEMANTICO (semver):
vA.B.C

                Cuándo sube?
A MAJOR         Breaking changes: Cambios que rompen compatibilidad con respecto a versiones anteriores.
B MINOR         Nuevas funcionalidades
                Funcionalidades marcadas como obsoletas (Deprecated)
C PATCH         Arreglos de defectos: BUG FIXes
---

Las reglas del juego en SOFTWARE CAMBIAN!
