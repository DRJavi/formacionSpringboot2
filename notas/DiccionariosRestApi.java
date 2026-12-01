package com.curso.diccionarios.rest.api;

import java.util.List;

import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;

/**
 * COPIA PARA LAS NOTAS del contrato REST, solo con las anotaciones de Spring.
 * El de verdad está en proyectos/diccionario/rest/api y lleva además las de OpenAPI.
 *
 * El contrato del servicio REST de diccionarios: qué rutas hay, qué se les pasa y qué
 * devuelven.
 *
 * Es una interfaz, y lleva ella las anotaciones, para que el contrato esté escrito una
 * sola vez y en un sitio que no tiene implementación. El controlador que lo implemente
 * hereda las rutas, y si se desvía del contrato no compila.
 */
@RequestMapping(path = DiccionariosRestApi.RUTA, produces = MediaType.APPLICATION_JSON_VALUE)
public interface DiccionariosRestApi {

    /** La versión va en la ruta para poder publicar una v2 sin romper a quien use la v1. */
    String RUTA = "/api/v1/diccionarios";

    @GetMapping
    ResponseEntity<List<DiccionarioDTO>> listarDiccionarios();

    @GetMapping("/{idioma}")
    ResponseEntity<DiccionarioDTO> obtenerDiccionario(
            @PathVariable("idioma") String idioma);

    @GetMapping("/{idioma}/palabras/{palabra}")
    ResponseEntity<PalabraDTO> buscarPalabra(
            @PathVariable("idioma") String idioma,
            @PathVariable("palabra") String palabra);

}
