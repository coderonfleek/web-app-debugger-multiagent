# Example Troubleshooting Sessions

This document shows example interactions with the Web App Troubleshooting Assistant.

## Example 1: React Blank Screen

**User:** My React app shows a blank white screen in production but works in dev.

**Assistant:** [Loads frontend skill] A blank white screen typically indicates a JavaScript error. Let me help diagnose:

1. Open DevTools (F12) and check Console for errors
2. Check if environment variables use REACT_APP_ prefix  
3. Verify the build completed without errors

What do you see in the console?

**User:** It says "process is not defined"

**Assistant:** That error means Node.js code is running in the browser. The fix depends on your bundler:

For Vite: Use `import.meta.env.VITE_*` instead of `process.env`
For Webpack 5: Add ProvidePlugin for process

## Example 2: CORS Error

**User:** Getting CORS error when my React frontend calls my Express API

**Assistant:** [Loads network skill] CORS errors occur when the browser blocks cross-origin requests. Add these headers to your Express server:

```javascript
const cors = require('cors');
app.use(cors({
  origin: 'http://localhost:3000',
  credentials: true
}));
```

## Example 3: Database Connection Timeout

**User:** My app randomly fails with database connection timeout errors

**Assistant:** [Loads database skill] Connection timeouts usually indicate pool exhaustion. Check:

1. Are you closing connections after use?
2. What is your pool size vs concurrent requests?
3. Are there long-running queries holding connections?

Run this to check active connections:
```sql
SELECT count(*) FROM pg_stat_activity;
```

## Example 4: Multi-Skill Issue (API + Database)

**User:** My API returns 500 error and logs show database connection refused

**Assistant:** [Loads backend and database skills] This spans both API and database layers. Let me check both:

1. First, verify database is running: `pg_isready -h localhost`
2. Check your connection string format
3. Verify credentials in environment variables
4. Check if database allows connections from your app server

What does `pg_isready` return?
