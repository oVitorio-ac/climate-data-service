package com.climate.api.service;

import com.climate.api.model.Weather;
import com.climate.api.repository.WeatherRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.time.LocalDate;
import java.util.List;
import java.util.Optional;

@Service
public class WeatherService {
    
    @Autowired
    private WeatherRepository weatherRepository;
    
    /**
     * Lista todos os registros de clima armazenados
     */
    public List<Weather> listAll() {
        return weatherRepository.findAllByOrderByCreatedAtDesc();
    }
    
    /**
     * Filtra dados por cidade
     */
    public List<Weather> findByCity(String city) {
        return weatherRepository.findByCityIgnoreCaseOrderByCreatedAtDesc(city);
    }
    
    /**
     * Retorna o dado mais recente do dia para a cidade
     */
    public Optional<Weather> findTodayByCity(String city) {
        LocalDate today = LocalDate.now();
        return weatherRepository.findFirstByCityAndDateOrderByCreatedAtDesc(city, today);
    }
    
    /**
     * Busca o registro mais recente de uma cidade (independente da data)
     */
    public Optional<Weather> findMostRecentByCity(String city) {
        return weatherRepository.findFirstByCityIgnoreCaseOrderByCreatedAtDesc(city);
    }
} 