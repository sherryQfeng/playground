# 🌤️ Texas Weather Analysis MCP Server

A comprehensive **Model Context Protocol (MCP) Server** for analyzing weather patterns across Texas cities. This project provides weather forecasting, trend analysis, regional comparisons, and generates detailed markdown reports with beautiful visualizations.

## 🚀 Quick Start (20 minutes to running!)

### Prerequisites
- Node.js 18+ installed
- Basic terminal/command line knowledge

### 1. Install Dependencies
```bash
npm install
```

### 2. Security Check (Optional but Recommended)
```bash
npm run security-check
```
This verifies your API keys will be protected from accidental git commits.

### 3. Start the MCP Server
```bash
npm start
```

### 4. Launch the Web Interface
```bash
# In a new terminal window
npm run web
```

Then open your browser to: **http://localhost:3000**

### 5. Optional: Enable AI-Powered Reports 🤖
```bash
# Get your OpenAI API key from https://platform.openai.com/api-keys
# Create .env file
cp env.example .env

# Edit .env and add your API key:
# OPENAI_API_KEY=sk-your-key-here

# Restart servers to enable AI features
```

See **[OPENAI_SETUP.md](OPENAI_SETUP.md)** for detailed AI integration guide.

## 🎯 What This MCP Server Does

### Core Features
- 🏙️ **City Weather Analysis**: Comprehensive weather data analysis for any Texas city
- 🗺️ **Neighbor Discovery**: Find and analyze nearby cities within a specified radius
- 📊 **Visual Comparisons**: Beautiful charts showing temperature and humidity trends
- 🤖 **AI-Powered Reports**: Generate intelligent markdown reports using OpenAI (optional)
- 📋 **Traditional Reports**: Detailed research reports with graceful fallback
- 🌡️ **Historical Trends**: Analyze seasonal variations and historical weather patterns

### Sample Cities Available
- Houston, Dallas, Austin, San Antonio
- Fort Worth, El Paso, Arlington, Corpus Christi
- Plano, Lubbock
- *All with real sample weather data from 2024*

## 🛠️ How to Use

### Web Interface (Easiest)
1. Open http://localhost:3000
2. Select a Texas city from the dropdown
3. Choose search radius (50-500 km)
4. Click "🔍 Analyze Weather"
5. View interactive charts, statistics, and comprehensive reports!

### MCP Server Tools
The server provides these tools for AI assistants:

#### `analyze_city_weather`
```json
{
  "city_name": "Houston",
  "include_neighbors": true,
  "radius_km": 200
}
```

#### `get_city_neighbors`
```json
{
  "city_name": "Austin",
  "radius_km": 150
}
```

#### `compare_cities`
```json
{
  "cities": ["Dallas", "Houston", "Austin"]
}
```

#### `generate_weather_report`
```json
{
  "city_name": "San Antonio"
}
```

## 📁 Project Structure

```
texas-weather-mcp-server/
├── src/
│   ├── server.js              # Main MCP server
│   ├── weather-utils.js       # Weather analysis functions
│   ├── report-generator.js    # Markdown report generation
│   ├── web-server.js         # Web interface server
│   ├── weather-data.csv      # Sample Texas weather dataset
│   └── public/
│       └── index.html        # Beautiful web UI
├── package.json
└── README.md
```

## 🔧 Understanding MCP (Model Context Protocol)

MCP is a standardized way for AI assistants to access external tools and data sources. This server:

1. **Exposes Tools**: AI assistants can call weather analysis functions
2. **Provides Data**: Serves structured weather information
3. **Generates Reports**: Creates markdown documents for analysis
4. **Enables Integration**: Can be used with Claude, ChatGPT, and other AI systems

## 📊 Sample Analysis Output

When you analyze a city like "Houston", you get:

### Statistics
- Average temperatures (high/low)
- Humidity levels
- Precipitation data
- Wind speed analysis
- Seasonal breakdowns

### Neighboring Cities
- Distance-based city discovery
- Comparative weather data
- Geographic relationships

### Visual Charts
- Temperature trend lines
- Humidity level graphs
- Historical comparisons

### Research Report
A complete markdown report including:
- Executive summary
- Detailed weather analysis
- Regional comparisons
- Seasonal insights
- Travel recommendations

## 🌟 Example Use Cases

### For Developers
- Learn MCP server development
- Understand weather data analysis
- Practice with CSV data processing
- Build visualization systems

### For Weather Enthusiasts
- Compare Texas cities for relocation
- Analyze regional weather patterns
- Plan travel based on weather trends
- Study climate variations

### For AI Integration
- Add weather capabilities to AI assistants
- Provide data-driven weather insights
- Generate automated weather reports
- Enable location-based recommendations

## 💡 Technical Features

### Data Processing
- CSV parsing and analysis
- Geographic distance calculations
- Statistical aggregations
- Trend analysis algorithms

### Visualization
- Chart.js integration
- Interactive temperature/humidity graphs
- Real-time data updates
- Responsive design

### Report Generation
- Markdown formatting
- Automated insights
- Comparative analysis
- Professional formatting

## 🚀 Extending the Server

### Adding More Data
1. Update `weather-data.csv` with additional cities/dates
2. The server automatically loads new data
3. No code changes required!

### Custom Analysis
- Modify `weather-utils.js` for new calculations
- Add tools in `server.js`
- Update the web interface in `public/index.html`

### Integration with Real APIs
- Replace CSV data with live weather APIs
- Add real-time forecasting
- Implement historical data fetching

## 🎓 Learning Outcomes

After building this project, you'll understand:
- MCP server architecture and implementation
- Weather data analysis and visualization
- REST API development with Express.js
- Frontend development with vanilla JavaScript
- CSV data processing in Node.js
- Chart.js for data visualization
- Markdown report generation

## 🤝 Next Steps

1. **Try Different Cities**: Experiment with all available Texas cities
2. **Customize the UI**: Modify colors, layouts, and features
3. **Add New Features**: Weather alerts, forecasting, or more cities
4. **Integrate with AI**: Use the MCP server with Claude or other AI assistants
5. **Deploy**: Host on cloud platforms for public access

## 🐛 Troubleshooting

**Server won't start?**
- Check Node.js version (18+)
- Run `npm install` first
- Ensure port 3000 is available

**No cities showing?**
- Verify `weather-data.csv` exists in `src/`
- Check console for loading errors

**Charts not displaying?**
- Ensure Chart.js CDN is accessible
- Check browser console for JavaScript errors

---

**Built for beginners in 20 minutes! 🚀**
*This MCP server demonstrates practical AI integration, data analysis, and web development concepts in an easy-to-understand package.*

