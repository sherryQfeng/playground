# 🔧 Troubleshooting Guide

## NPM Installation Errors

### Problem: Dependency Resolution Conflicts
```
npm error ERESOLVE unable to resolve dependency tree
```

### Solutions (in order of preference):

#### 1. **Legacy Peer Dependencies** ✅ (RECOMMENDED)
```bash
npm install --legacy-peer-deps
```
This tells npm to use the legacy (npm v6) peer dependency resolution algorithm.

#### 2. **Force Installation**
```bash
npm install --force
```
This bypasses dependency conflict checks (use with caution).

#### 3. **Clear Cache First**
```bash
npm cache clean --force
npm install --legacy-peer-deps
```

#### 4. **Delete node_modules and try again**
```bash
rm -rf node_modules package-lock.json
npm install --legacy-peer-deps
```

## Common Issues

### Port Already in Use
If you get "Port 3000 is already in use":
```bash
# Find and kill the process using port 3000
lsof -ti:3000 | xargs kill -9

# Or use a different port
PORT=3001 npm run web
```

### MCP Server Connection Issues
If the MCP server won't start:
1. Check that all dependencies are installed
2. Verify Node.js version: `node --version` (should be 18+)
3. Check for typos in the CSV file path

### Chart.js Not Loading
If charts don't appear in the web interface:
1. Check internet connection (Chart.js loads from CDN)
2. Check browser console for JavaScript errors
3. Verify the server is running on port 3000

### CSV Data Issues
If cities aren't loading:
1. Verify `src/weather-data.csv` exists
2. Check CSV format (no extra commas or quotes)
3. Ensure proper encoding (UTF-8)

## Quick Verification Commands

```bash
# Check Node.js version
node --version

# Check npm version
npm --version

# Verify project structure
ls -la src/

# Test CSV loading
node -e "
import fs from 'fs';
import csv from 'csv-parser';
const results = [];
fs.createReadStream('src/weather-data.csv')
  .pipe(csv())
  .on('data', (data) => results.push(data))
  .on('end', () => console.log(\`Loaded \${results.length} records\`));
"
```

## Success Indicators

✅ **Dependencies installed correctly:**
```
added 77 packages, and audited 78 packages
found 0 vulnerabilities
```

✅ **MCP Server running:**
```
Texas Weather MCP Server running on stdio
Loaded 30 weather records
```

✅ **Web Server running:**
```
Weather Analysis Web Server running at http://localhost:3000
Try analyzing cities like: Houston, Dallas, Austin, San Antonio
```

## Getting Help

If you're still having issues:

1. **Check the logs:** Look for specific error messages
2. **Verify Node.js version:** Must be 18 or higher
3. **Check firewall:** Ensure ports 3000 is accessible
4. **Try a fresh install:**
   ```bash
   rm -rf node_modules package-lock.json
   npm cache clean --force
   npm install --legacy-peer-deps
   ```

## Alternative Approaches

### If npm continues to fail:

#### Use Yarn instead:
```bash
# Install Yarn
npm install -g yarn

# Install dependencies
yarn install

# Run scripts
yarn start
yarn web
```

#### Use pnpm:
```bash
# Install pnpm
npm install -g pnpm

# Install dependencies
pnpm install

# Run scripts
pnpm start
pnpm web
```

## Development Tips

- Use `npm run dev` for auto-restart during development
- Check browser DevTools Console for frontend errors
- Use `console.log()` in server files for debugging
- Test API endpoints directly: `curl http://localhost:3000/api/cities`

---
**Most Common Fix:** `npm install --legacy-peer-deps` ✅
