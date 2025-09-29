import fs from 'fs';
import path from 'path';
import csv from 'csv-parser';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// Load weather data from CSV
export async function loadWeatherData() {
    return new Promise((resolve, reject) => {
        const results = [];
        const csvPath = path.join(__dirname, 'weather-data.csv');
        
        fs.createReadStream(csvPath)
            .pipe(csv())
            .on('data', (data) => results.push(data))
            .on('end', () => resolve(results))
            .on('error', reject);
    });
}

// Calculate distance between two coordinates
function calculateDistance(lat1, lon1, lat2, lon2) {
    const R = 6371; // Earth's radius in km
    const dLat = (lat2 - lat1) * Math.PI / 180;
    const dLon = (lon2 - lon1) * Math.PI / 180;
    const a = Math.sin(dLat/2) * Math.sin(dLat/2) +
        Math.cos(lat1 * Math.PI / 180) * Math.cos(lat2 * Math.PI / 180) *
        Math.sin(dLon/2) * Math.sin(dLon/2);
    const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1-a));
    return R * c;
}

// Find neighboring cities within a radius
export function findNeighboringCities(targetCity, weatherData, radiusKm = 500) {
    if (!targetCity || !weatherData) return [];
    
    const target = weatherData.find(d => 
        d.city && d.city.toLowerCase() === targetCity.toLowerCase()
    );
    
    if (!target) return [];
    
    // Get unique cities first
    const uniqueCities = new Map();
    weatherData.forEach(d => {
        if (d.city && d.city !== target.city) {
            if (!uniqueCities.has(d.city)) {
                uniqueCities.set(d.city, d);
            }
        }
    });
    
    const neighbors = Array.from(uniqueCities.values())
        .map(city => ({
            ...city,
            distance: calculateDistance(
                parseFloat(target.lat),
                parseFloat(target.lng),
                parseFloat(city.lat),
                parseFloat(city.lng)
            )
        }))
        .filter(city => city.distance <= radiusKm && !isNaN(city.distance))
        .sort((a, b) => a.distance - b.distance)
        .slice(0, 5); // Top 5 neighbors
    
    return neighbors;
}

// Analyze weather trends for a city
export function analyzeWeatherTrends(cityName, weatherData) {
    if (!cityName || !weatherData) return null;
    
    const cityData = weatherData.filter(d => 
        d.city && d.city.toLowerCase() === cityName.toLowerCase()
    );
    
    if (cityData.length === 0) return null;
    
    const trends = {
        city: cityName,
        dataPoints: cityData.length,
        temperatureRange: {
            highest: Math.max(...cityData.map(d => parseInt(d.temp_high))),
            lowest: Math.min(...cityData.map(d => parseInt(d.temp_low))),
            avgHigh: Math.round(cityData.reduce((sum, d) => sum + parseInt(d.temp_high), 0) / cityData.length),
            avgLow: Math.round(cityData.reduce((sum, d) => sum + parseInt(d.temp_low), 0) / cityData.length)
        },
        avgHumidity: Math.round(cityData.reduce((sum, d) => sum + parseInt(d.humidity), 0) / cityData.length),
        totalPrecipitation: cityData.reduce((sum, d) => sum + parseFloat(d.precipitation), 0),
        avgWindSpeed: Math.round(cityData.reduce((sum, d) => sum + parseInt(d.wind_speed), 0) / cityData.length),
        commonConditions: getMostCommonConditions(cityData),
        seasonalData: getSeasonalBreakdown(cityData)
    };
    
    return trends;
}

function getMostCommonConditions(data) {
    const conditionCounts = {};
    data.forEach(d => {
        conditionCounts[d.condition] = (conditionCounts[d.condition] || 0) + 1;
    });
    
    return Object.entries(conditionCounts)
        .sort(([,a], [,b]) => b - a)
        .slice(0, 3)
        .map(([condition, count]) => ({ condition, count }));
}

function getSeasonalBreakdown(data) {
    const seasons = {
        winter: [],
        summer: [],
        other: []
    };
    
    data.forEach(d => {
        const month = new Date(d.date).getMonth() + 1;
        if (month === 12 || month <= 2) {
            seasons.winter.push(d);
        } else if (month >= 6 && month <= 8) {
            seasons.summer.push(d);
        } else {
            seasons.other.push(d);
        }
    });
    
    return {
        winter: seasons.winter.length > 0 ? {
            avgHigh: Math.round(seasons.winter.reduce((sum, d) => sum + parseInt(d.temp_high), 0) / seasons.winter.length),
            avgLow: Math.round(seasons.winter.reduce((sum, d) => sum + parseInt(d.temp_low), 0) / seasons.winter.length)
        } : null,
        summer: seasons.summer.length > 0 ? {
            avgHigh: Math.round(seasons.summer.reduce((sum, d) => sum + parseInt(d.temp_high), 0) / seasons.summer.length),
            avgLow: Math.round(seasons.summer.reduce((sum, d) => sum + parseInt(d.temp_low), 0) / seasons.summer.length)
        } : null
    };
}

// Generate comparative analysis
export function compareWeatherData(targetCity, neighbors, weatherData) {
    const targetTrends = analyzeWeatherTrends(targetCity, weatherData);
    const neighborTrends = neighbors.map(neighbor => 
        analyzeWeatherTrends(neighbor.city, weatherData)
    ).filter(Boolean);
    
    return {
        target: targetTrends,
        neighbors: neighborTrends,
        comparison: {
            temperatureRanking: rankByTemperature([targetTrends, ...neighborTrends]),
            humidityRanking: rankByHumidity([targetTrends, ...neighborTrends]),
            precipitationRanking: rankByPrecipitation([targetTrends, ...neighborTrends])
        }
    };
}

function rankByTemperature(trends) {
    return trends
        .sort((a, b) => b.temperatureRange.avgHigh - a.temperatureRange.avgHigh)
        .map((trend, index) => ({
            rank: index + 1,
            city: trend.city,
            avgHigh: trend.temperatureRange.avgHigh,
            avgLow: trend.temperatureRange.avgLow
        }));
}

function rankByHumidity(trends) {
    return trends
        .sort((a, b) => b.avgHumidity - a.avgHumidity)
        .map((trend, index) => ({
            rank: index + 1,
            city: trend.city,
            humidity: trend.avgHumidity
        }));
}

function rankByPrecipitation(trends) {
    return trends
        .sort((a, b) => b.totalPrecipitation - a.totalPrecipitation)
        .map((trend, index) => ({
            rank: index + 1,
            city: trend.city,
            precipitation: trend.totalPrecipitation
        }));
}

