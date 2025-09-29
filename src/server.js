#!/usr/bin/env node

import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import {
    CallToolRequestSchema,
    ListToolsRequestSchema,
} from '@modelcontextprotocol/sdk/types.js';

import { 
    loadWeatherData, 
    findNeighboringCities, 
    analyzeWeatherTrends, 
    compareWeatherData 
} from './weather-utils.js';
import { generateWeatherReport } from './report-generator.js';

class WeatherMCPServer {
    constructor() {
        this.server = new Server(
            {
                name: 'texas-weather-server',
                version: '1.0.0',
            },
            {
                capabilities: {
                    tools: {},
                },
            }
        );

        this.weatherData = null;
        this.setupToolHandlers();
    }

    async initialize() {
        try {
            this.weatherData = await loadWeatherData();
            console.error(`Loaded ${this.weatherData.length} weather records`);
        } catch (error) {
            console.error('Failed to load weather data:', error);
            throw error;
        }
    }

    setupToolHandlers() {
        this.server.setRequestHandler(ListToolsRequestSchema, async () => {
            return {
                tools: [
                    {
                        name: 'analyze_city_weather',
                        description: 'Analyze weather patterns for a Texas city and generate a comprehensive report',
                        inputSchema: {
                            type: 'object',
                            properties: {
                                city_name: {
                                    type: 'string',
                                    description: 'Name of the Texas city to analyze',
                                },
                                include_neighbors: {
                                    type: 'boolean',
                                    description: 'Whether to include neighboring cities in analysis',
                                    default: true,
                                },
                                radius_km: {
                                    type: 'number',
                                    description: 'Radius in kilometers to search for neighboring cities',
                                    default: 200,
                                },
                            },
                            required: ['city_name'],
                        },
                    },
                    {
                        name: 'get_city_neighbors',
                        description: 'Find neighboring cities within a specified radius',
                        inputSchema: {
                            type: 'object',
                            properties: {
                                city_name: {
                                    type: 'string',
                                    description: 'Name of the Texas city',
                                },
                                radius_km: {
                                    type: 'number',
                                    description: 'Search radius in kilometers',
                                    default: 200,
                                },
                            },
                            required: ['city_name'],
                        },
                    },
                    {
                        name: 'compare_cities',
                        description: 'Compare weather patterns between multiple Texas cities',
                        inputSchema: {
                            type: 'object',
                            properties: {
                                cities: {
                                    type: 'array',
                                    items: { type: 'string' },
                                    description: 'Array of city names to compare',
                                },
                            },
                            required: ['cities'],
                        },
                    },
                    {
                        name: 'generate_weather_report',
                        description: 'Generate a comprehensive markdown weather report for a city',
                        inputSchema: {
                            type: 'object',
                            properties: {
                                city_name: {
                                    type: 'string',
                                    description: 'Name of the Texas city for the report',
                                },
                            },
                            required: ['city_name'],
                        },
                    },
                ],
            };
        });

        this.server.setRequestHandler(CallToolRequestSchema, async (request) => {
            const { name, arguments: args } = request.params;

            try {
                switch (name) {
                    case 'analyze_city_weather':
                        return await this.analyzeCityWeather(args);
                    case 'get_city_neighbors':
                        return await this.getCityNeighbors(args);
                    case 'compare_cities':
                        return await this.compareCities(args);
                    case 'generate_weather_report':
                        return await this.generateReport(args);
                    default:
                        throw new Error(`Unknown tool: ${name}`);
                }
            } catch (error) {
                return {
                    content: [
                        {
                            type: 'text',
                            text: `Error: ${error.message}`,
                        },
                    ],
                };
            }
        });
    }

    async analyzeCityWeather(args) {
        const { city_name, include_neighbors = true, radius_km = 200 } = args;
        
        if (!this.weatherData) {
            throw new Error('Weather data not loaded');
        }

        const cityTrends = analyzeWeatherTrends(city_name, this.weatherData);
        if (!cityTrends) {
            throw new Error(`City "${city_name}" not found in weather data`);
        }

        let result = {
            city: city_name,
            analysis: cityTrends,
        };

        if (include_neighbors) {
            const neighbors = findNeighboringCities(city_name, this.weatherData, radius_km);
            const comparison = compareWeatherData(city_name, neighbors, this.weatherData);
            
            result.neighbors = neighbors;
            result.comparison = comparison;
        }

        return {
            content: [
                {
                    type: 'text',
                    text: JSON.stringify(result, null, 2),
                },
            ],
        };
    }

    async getCityNeighbors(args) {
        const { city_name, radius_km = 200 } = args;
        
        if (!this.weatherData) {
            throw new Error('Weather data not loaded');
        }

        const neighbors = findNeighboringCities(city_name, this.weatherData, radius_km);
        
        return {
            content: [
                {
                    type: 'text',
                    text: JSON.stringify({
                        city: city_name,
                        radius_km,
                        neighbors: neighbors.map(n => ({
                            city: n.city,
                            county: n.county,
                            distance: Math.round(n.distance),
                            coordinates: { lat: n.lat, lng: n.lng }
                        }))
                    }, null, 2),
                },
            ],
        };
    }

    async compareCities(args) {
        const { cities } = args;
        
        if (!this.weatherData) {
            throw new Error('Weather data not loaded');
        }

        const comparisons = cities.map(city => {
            const trends = analyzeWeatherTrends(city, this.weatherData);
            return trends ? { city, ...trends } : null;
        }).filter(Boolean);

        if (comparisons.length === 0) {
            throw new Error('No valid cities found in the provided list');
        }

        return {
            content: [
                {
                    type: 'text',
                    text: JSON.stringify({
                        comparison: comparisons,
                        summary: {
                            cities_analyzed: comparisons.length,
                            temperature_leader: comparisons.reduce((max, city) => 
                                city.temperatureRange.avgHigh > max.temperatureRange.avgHigh ? city : max
                            ).city,
                            humidity_leader: comparisons.reduce((max, city) => 
                                city.avgHumidity > max.avgHumidity ? city : max
                            ).city,
                        }
                    }, null, 2),
                },
            ],
        };
    }

    async generateReport(args) {
        const { city_name } = args;
        
        if (!this.weatherData) {
            throw new Error('Weather data not loaded');
        }

        const neighbors = findNeighboringCities(city_name, this.weatherData, 500);
        const analysis = compareWeatherData(city_name, neighbors, this.weatherData);
        
        if (!analysis.target) {
            throw new Error(`City "${city_name}" not found in weather data`);
        }

        const report = await generateWeatherReport(city_name, analysis, neighbors);

        return {
            content: [
                {
                    type: 'text',
                    text: report,
                },
            ],
        };
    }

    async run() {
        await this.initialize();
        const transport = new StdioServerTransport();
        await this.server.connect(transport);
        console.error('Texas Weather MCP Server running on stdio');
    }
}

const server = new WeatherMCPServer();
server.run().catch(console.error);

