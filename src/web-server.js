import express from 'express';
import cors from 'cors';
import path from 'path';
import { fileURLToPath } from 'url';
import { 
    loadWeatherData, 
    findNeighboringCities, 
    analyzeWeatherTrends, 
    compareWeatherData 
} from './weather-utils.js';
import { generateWeatherReport } from './report-generator.js';
import { openaiService } from './openai-service.js';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const app = express();
const PORT = 3000;

// Middleware
app.use(cors());
app.use(express.json());
app.use(express.static(path.join(__dirname, 'public')));

// Load weather data on startup
let weatherData;
(async () => {
    try {
        weatherData = await loadWeatherData();
        console.log(`Loaded ${weatherData.length} weather records`);
    } catch (error) {
        console.error('Failed to load weather data:', error);
    }
})();

// API Routes
app.get('/api/cities', (req, res) => {
    if (!weatherData) {
        return res.status(500).json({ error: 'Weather data not loaded' });
    }
    
    try {
        const cities = [...new Set(weatherData.map(d => d.city).filter(city => city && city.trim() !== ''))].sort();
        res.json({ cities });
    } catch (error) {
        res.status(500).json({ error: 'Failed to load cities: ' + error.message });
    }
});

app.get('/api/analyze/:cityName', (req, res) => {
    const { cityName } = req.params;
    const radiusKm = parseInt(req.query.radius) || 500;
    
    if (!weatherData) {
        return res.status(500).json({ error: 'Weather data not loaded' });
    }

    if (!cityName || cityName.trim() === '') {
        return res.status(400).json({ error: 'City name is required' });
    }

    try {
        const cityTrends = analyzeWeatherTrends(cityName.trim(), weatherData);
        if (!cityTrends) {
            return res.status(404).json({ error: `City "${cityName}" not found` });
        }

        const neighbors = findNeighboringCities(cityName, weatherData, radiusKm);
        const comparison = compareWeatherData(cityName, neighbors, weatherData);
        
        res.json({
            city: cityName,
            analysis: cityTrends,
            neighbors: neighbors.map(n => ({
                city: n.city,
                county: n.county,
                distance: Math.round(n.distance),
                coordinates: { lat: parseFloat(n.lat), lng: parseFloat(n.lng) }
            })),
            comparison
        });
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

app.get('/api/report/:cityName', async (req, res) => {
    const { cityName } = req.params;
    
    if (!weatherData) {
        return res.status(500).json({ error: 'Weather data not loaded' });
    }

    try {
        const neighbors = findNeighboringCities(cityName, weatherData, 500);
        const analysis = compareWeatherData(cityName, neighbors, weatherData);
        
        if (!analysis.target) {
            return res.status(404).json({ error: `City "${cityName}" not found` });
        }

        // Check if OpenAI is available before generating report
        const isAIAvailable = openaiService.isAvailable;
        const startTime = Date.now();
        
        const report = await generateWeatherReport(cityName, analysis, neighbors);
        
        const generationTime = Date.now() - startTime;
        const isAIGenerated = isAIAvailable && generationTime > 1000; // AI takes longer
        
        res.json({ 
            report,
            metadata: {
                generatedBy: isAIGenerated ? 'OpenAI' : 'Traditional',
                aiAvailable: isAIAvailable,
                generationTime: generationTime,
                city: cityName,
                timestamp: new Date().toISOString()
            }
        });
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

app.get('/api/chart-data/:cityName', (req, res) => {
    const { cityName } = req.params;
    
    if (!weatherData) {
        return res.status(500).json({ error: 'Weather data not loaded' });
    }

    try {
        const cityData = weatherData.filter(d => 
            d.city.toLowerCase() === cityName.toLowerCase()
        );
        
        if (cityData.length === 0) {
            return res.status(404).json({ error: `City "${cityName}" not found` });
        }

        const chartData = {
            labels: cityData.map(d => new Date(d.date).toLocaleDateString()),
            datasets: [
                {
                    label: 'High Temperature (°F)',
                    data: cityData.map(d => parseInt(d.temp_high)),
                    borderColor: 'rgb(255, 99, 132)',
                    backgroundColor: 'rgba(255, 99, 132, 0.2)',
                    tension: 0.1
                },
                {
                    label: 'Low Temperature (°F)',
                    data: cityData.map(d => parseInt(d.temp_low)),
                    borderColor: 'rgb(54, 162, 235)',
                    backgroundColor: 'rgba(54, 162, 235, 0.2)',
                    tension: 0.1
                }
            ]
        };

        const humidityData = {
            labels: cityData.map(d => new Date(d.date).toLocaleDateString()),
            datasets: [{
                label: 'Humidity (%)',
                data: cityData.map(d => parseInt(d.humidity)),
                borderColor: 'rgb(75, 192, 192)',
                backgroundColor: 'rgba(75, 192, 192, 0.2)',
                tension: 0.1
            }]
        };

        res.json({ temperature: chartData, humidity: humidityData });
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

// OpenAI status endpoint
app.get('/api/openai-status', async (req, res) => {
    try {
        const status = await openaiService.testConnection();
        res.json({
            available: openaiService.isAvailable,
            ...status
        });
    } catch (error) {
        res.json({
            available: false,
            success: false,
            message: error.message
        });
    }
});

// Serve the main page
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

app.listen(PORT, () => {
    console.log(`Weather Analysis Web Server running at http://localhost:${PORT}`);
    console.log('Try analyzing cities like: Houston, Dallas, Austin, San Antonio');
});

