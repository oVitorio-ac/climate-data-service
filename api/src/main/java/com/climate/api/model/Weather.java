package com.climate.api.model;

import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDateTime;

@Entity
@Table(name = "weather")
public class Weather {
    
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @Column(name = "city", nullable = false, length = 100)
    private String city;
    
    @Column(name = "region", length = 100)
    private String region;
    
    @Column(name = "country", length = 100)
    private String country;
    
    @Column(name = "temp_c", precision = 4, scale = 1)
    private BigDecimal tempC;
    
    @Column(name = "wind_kph", precision = 5, scale = 1)
    private BigDecimal windKph;
    
    @Column(name = "humidity")
    private Integer humidity;
    
    @Column(name = "last_updated")
    private LocalDateTime lastUpdated;
    
    @Column(name = "created_at")
    private LocalDateTime createdAt;
    
    // Construtores
    public Weather() {}
    
    public Weather(String city, String region, String country, BigDecimal tempC, 
                 BigDecimal windKph, Integer humidity, LocalDateTime lastUpdated) {
        this.city = city;
        this.region = region;
        this.country = country;
        this.tempC = tempC;
        this.windKph = windKph;
        this.humidity = humidity;
        this.lastUpdated = lastUpdated;
        this.createdAt = LocalDateTime.now();
    }
    
    // Getters e Setters
    public Long getId() {
        return id;
    }
    
    public void setId(Long id) {
        this.id = id;
    }
    
    public String getCity() {
        return city;
    }
    
    public void setCity(String city) {
        this.city = city;
    }
    
    public String getRegion() {
        return region;
    }
    
    public void setRegion(String region) {
        this.region = region;
    }
    
    public String getCountry() {
        return country;
    }
    
    public void setCountry(String country) {
        this.country = country;
    }
    
    public BigDecimal getTempC() {
        return tempC;
    }
    
    public void setTempC(BigDecimal tempC) {
        this.tempC = tempC;
    }
    
    public BigDecimal getWindKph() {
        return windKph;
    }
    
    public void setWindKph(BigDecimal windKph) {
        this.windKph = windKph;
    }
    
    public Integer getHumidity() {
        return humidity;
    }
    
    public void setHumidity(Integer humidity) {
        this.humidity = humidity;
    }
    
    public LocalDateTime getLastUpdated() {
        return lastUpdated;
    }
    
    public void setLastUpdated(LocalDateTime lastUpdated) {
        this.lastUpdated = lastUpdated;
    }
    
    public LocalDateTime getCreatedAt() {
        return createdAt;
    }
    
    public void setCreatedAt(LocalDateTime createdAt) {
        this.createdAt = createdAt;
    }
} 