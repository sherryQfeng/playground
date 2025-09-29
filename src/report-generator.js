import { openaiService } from './openai-service.js';

// Generate markdown research report with AI enhancement
export async function generateWeatherReport(cityName, analysis, neighbors) {
    // Check if OpenAI is available first
    if (!openaiService.isAvailable) {
        console.log(`📝 OpenAI not configured, using traditional report generation for ${cityName}`);
        return generateTraditionalReport(cityName, analysis, neighbors);
    }
    
    // Try OpenAI generation
    try {
        console.log(`🤖 Attempting AI-powered report generation for ${cityName}...`);
        const aiReport = await openaiService.generateWeatherReport(cityName, analysis, neighbors);
        if (aiReport) {
            console.log(`✅ Successfully generated AI-powered report for ${cityName}`);
            return aiReport;
        } else {
            console.log(`⚠️  AI generation returned null for ${cityName}, using fallback`);
        }
    } catch (error) {
        console.log(`❌ AI generation failed for ${cityName}: ${error.message}`);
        console.log(`📝 Falling back to traditional report generation`);
    }
    
    // Fallback to traditional report generation
    return generateTraditionalReport(cityName, analysis, neighbors);
}

// Traditional report generation (fallback)
function generateTraditionalReport(cityName, analysis, neighbors) {
    const { target, comparison } = analysis;
    
    const report = `# Weather Analysis Report: ${cityName}, Texas

## Executive Summary
This report provides a comprehensive weather analysis for **${cityName}**, comparing it with ${neighbors.length} neighboring cities within a 200km radius.

## City Overview
- **Location**: ${cityName}, Texas
- **Data Points Analyzed**: ${target.dataPoints} weather observations
- **Analysis Period**: Historical data from 2024

## Temperature Analysis

### ${cityName} Temperature Profile
- **Average High**: ${target.temperatureRange.avgHigh}°F
- **Average Low**: ${target.temperatureRange.avgLow}°F
- **Highest Recorded**: ${target.temperatureRange.highest}°F
- **Lowest Recorded**: ${target.temperatureRange.lowest}°F
- **Temperature Range**: ${target.temperatureRange.highest - target.temperatureRange.lowest}°F

### Seasonal Breakdown
${target.seasonalData.winter ? `
**Winter (Dec-Feb)**
- Average High: ${target.seasonalData.winter.avgHigh}°F
- Average Low: ${target.seasonalData.winter.avgLow}°F` : ''}

${target.seasonalData.summer ? `
**Summer (Jun-Aug)**
- Average High: ${target.seasonalData.summer.avgHigh}°F
- Average Low: ${target.seasonalData.summer.avgLow}°F` : ''}

### Regional Temperature Comparison
${comparison.temperatureRanking.map((city, index) => 
    `${index + 1}. **${city.city}**: ${city.avgHigh}°F high, ${city.avgLow}°F low${city.city === cityName ? ' ⭐ (Target City)' : ''}`
).join('\n')}

## Weather Conditions Analysis

### ${cityName} Weather Patterns
- **Average Humidity**: ${target.avgHumidity}%
- **Total Precipitation**: ${target.totalPrecipitation}" annually
- **Average Wind Speed**: ${target.avgWindSpeed} mph

### Most Common Weather Conditions
${target.commonConditions.map((condition, index) => 
    `${index + 1}. **${condition.condition}** (${condition.count} occurrences)`
).join('\n')}

## Regional Comparisons

### Humidity Rankings
${comparison.humidityRanking.map((city, index) => 
    `${index + 1}. **${city.city}**: ${city.humidity}%${city.city === cityName ? ' ⭐' : ''}`
).join('\n')}

### Precipitation Rankings
${comparison.precipitationRanking.map((city, index) => 
    `${index + 1}. **${city.city}**: ${city.precipitation}"${city.city === cityName ? ' ⭐' : ''}`
).join('\n')}

## Neighboring Cities Analysis

${neighbors.map(neighbor => `
### ${neighbor.city} (${Math.round(neighbor.distance)}km away)
- **County**: ${neighbor.county}
- **Distance**: ${Math.round(neighbor.distance)} kilometers
- **Coordinates**: ${neighbor.lat}, ${neighbor.lng}
`).join('')}

## Key Insights & Recommendations

### Climate Characteristics
${generateInsights(cityName, target, comparison)}

### Travel & Planning Recommendations
- **Best Weather Months**: ${getBestMonths(target)}
- **Weather Preparedness**: ${getWeatherPreparedness(target)}
- **Comparison to Neighbors**: ${getComparisonInsights(cityName, comparison)}

## Historical Context
Based on the available data, ${cityName} shows ${getHistoricalContext(target)} weather patterns typical of its Texas location.

## Data Sources
- Weather data compiled from historical observations
- Geographic coordinates from standard mapping services
- Analysis period: 2024 weather records

---
*Report generated on ${new Date().toLocaleDateString()} using MCP Weather Analysis Server*
`;

    return report;
}

function generateInsights(cityName, target, comparison) {
    const insights = [];
    
    // Temperature insights
    const tempRank = comparison.temperatureRanking.findIndex(city => city.city === cityName) + 1;
    if (tempRank <= 2) {
        insights.push(`${cityName} is among the hottest cities in the region (rank #${tempRank})`);
    } else if (tempRank >= comparison.temperatureRanking.length - 1) {
        insights.push(`${cityName} has relatively cooler temperatures compared to neighboring cities`);
    }
    
    // Humidity insights
    const humidityRank = comparison.humidityRanking.findIndex(city => city.city === cityName) + 1;
    if (target.avgHumidity > 70) {
        insights.push(`High humidity levels (${target.avgHumidity}%) indicate a humid subtropical climate`);
    }
    
    // Precipitation insights
    if (target.totalPrecipitation > 2.0) {
        insights.push(`Above-average precipitation levels suggest frequent weather activity`);
    }
    
    return insights.join('. ') + '.';
}

function getBestMonths(target) {
    if (target.seasonalData.winter && target.seasonalData.summer) {
        const winterHigh = target.seasonalData.winter.avgHigh;
        const summerHigh = target.seasonalData.summer.avgHigh;
        
        if (summerHigh > 90) {
            return "Spring and Fall months for moderate temperatures";
        } else {
            return "Year-round pleasant weather with mild seasonal variations";
        }
    }
    return "Spring and Fall typically offer the most comfortable weather";
}

function getWeatherPreparedness(target) {
    const tips = [];
    
    if (target.avgHumidity > 70) {
        tips.push("prepare for high humidity");
    }
    if (target.avgWindSpeed > 15) {
        tips.push("expect windy conditions");
    }
    if (target.totalPrecipitation > 2.0) {
        tips.push("pack rain gear");
    }
    
    return tips.length > 0 ? tips.join(", ") : "generally mild weather conditions";
}

function getComparisonInsights(cityName, comparison) {
    const tempRank = comparison.temperatureRanking.findIndex(city => city.city === cityName) + 1;
    const total = comparison.temperatureRanking.length;
    
    if (tempRank === 1) {
        return `${cityName} has the highest average temperatures in the region`;
    } else if (tempRank === total) {
        return `${cityName} has the coolest average temperatures among analyzed cities`;
    } else {
        return `${cityName} ranks #${tempRank} out of ${total} cities for average temperature`;
    }
}

function getHistoricalContext(target) {
    if (target.temperatureRange.highest - target.temperatureRange.lowest > 60) {
        return "significant seasonal variation in";
    } else {
        return "relatively stable";
    }
}

