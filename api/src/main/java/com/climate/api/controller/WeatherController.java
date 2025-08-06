package com.climate.api.controller;

import com.climate.api.model.Weather;
import com.climate.api.service.WeatherService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/clima")
@CrossOrigin(origins = "*")
public class WeatherController {
    
    @Autowired
    private WeatherService weatherService;
    
    /**
     * GET /clima → Lista todos os registros de clima armazenados
     */
    @GetMapping
    public ResponseEntity<List<Weather>> listarTodos() {
        List<Weather> weathers = weatherService.listAll();
        return ResponseEntity.ok(weathers);
    }
    
    /**
     * GET /clima/{cidade} → Filtra dados por cidade
     */
    @GetMapping("/{cidade}")
    public ResponseEntity<List<Weather>> buscarPorCidade(@PathVariable("cidade") String cidade) {
        List<Weather> weathers = weatherService.findByCity(cidade);
        if (weathers.isEmpty()) {
            return ResponseEntity.notFound().build();
        }
        return ResponseEntity.ok(weathers);
    }
    
    /**
     * GET /clima/{cidade}/hoje → Retorna o dado mais recente do dia para a cidade
     */
    @GetMapping("/{cidade}/hoje")
    public ResponseEntity<Weather> buscarHojePorCidade(@PathVariable("cidade") String cidade) {
        return weatherService.findTodayByCity(cidade)
                .map(ResponseEntity::ok)
                .orElse(ResponseEntity.notFound().build());
    }
    
    /**
     * Endpoint adicional: GET /clima/{cidade}/recente → Retorna o dado mais recente da cidade
     */
    @GetMapping("/{cidade}/recente")
    public ResponseEntity<Weather> buscarMaisRecentePorCidade(@PathVariable("cidade") String cidade) {
        return weatherService.findMostRecentByCity(cidade)
                .map(ResponseEntity::ok)
                .orElse(ResponseEntity.notFound().build());
    }
    
    /**
     * Health check endpoint
     */
    @GetMapping("/health")
    public ResponseEntity<String> health() {
        return ResponseEntity.ok("Climate Data Service API is running!");
    }
} 