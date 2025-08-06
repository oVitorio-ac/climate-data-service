package com.climate.api.repository;

import com.climate.api.model.Weather;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import java.time.LocalDate;
import java.util.List;
import java.util.Optional;

@Repository
public interface WeatherRepository extends JpaRepository<Weather, Long> {
    /**
     * Busca todos os registros de uma cidade específica
     */
    List<Weather> findByCityIgnoreCaseOrderByCreatedAtDesc(String city);

    /**
     * Busca o registro mais recente de uma cidade específica
     */
    Optional<Weather> findFirstByCityIgnoreCaseOrderByCreatedAtDesc(String city);

    /**
     * Busca o registro mais recente do dia para uma cidade específica
     */
    @Query("SELECT w FROM Weather w WHERE LOWER(w.city) = LOWER(:city) " +
           "AND DATE(w.createdAt) = :date " +
           "ORDER BY w.createdAt DESC")
    List<Weather> findByCityAndDateOrderByCreatedAtDesc(
        @Param("city") String city,
        @Param("date") LocalDate date
    );

    /**
     * Busca o registro mais recente do dia para uma cidade específica
     */
    @Query("SELECT w FROM Weather w WHERE LOWER(w.city) = LOWER(:city) " +
           "AND DATE(w.createdAt) = :date " +
           "ORDER BY w.createdAt DESC")
    Optional<Weather> findFirstByCityAndDateOrderByCreatedAtDesc(
        @Param("city") String city,
        @Param("date") LocalDate date
    );

    /**
     * Busca todos os registros ordenados por data de criação (mais recentes primeiro)
     */
    List<Weather> findAllByOrderByCreatedAtDesc();
} 