# 🚀 Deployment Guide

## Vercel Deployment

### Prerequisites
- GitHub account
- Vercel account (free at vercel.com)
- Your project pushed to GitHub

### Step 1: Prepare Your Repository
1. Make sure all files are committed to your GitHub repository
2. Ensure `vercel.json`, `requirements.txt`, and `api/index.py` are in the root directory

### Step 2: Deploy to Vercel
1. Go to [vercel.com](https://vercel.com)
2. Sign in with your GitHub account
3. Click "New Project"
4. Import your `akashraajputh/wall_robot` repository
5. Vercel will automatically detect it's a Python project
6. Click "Deploy"

### Step 3: Configure Environment Variables (if needed)
- Go to your project dashboard
- Click "Settings" → "Environment Variables"
- Add any required environment variables

### Step 4: Access Your Deployed App
- Vercel will provide you with a URL like `https://your-project-name.vercel.app`
- Your app will be live and accessible worldwide!

## Alternative: Railway Deployment

### Step 1: Install Railway CLI
```bash
npm install -g @railway/cli
```

### Step 2: Login and Deploy
```bash
railway login
railway init
railway up
```

## Alternative: Render Deployment

1. Go to [render.com](https://render.com)
2. Connect your GitHub account
3. Create a new "Web Service"
4. Select your repository
5. Configure:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python -m uvicorn app.main:app --host 0.0.0.0 --port $PORT`
6. Deploy!

## Environment Variables

If you need to set environment variables:

### Vercel
- Project Settings → Environment Variables

### Railway
- Use Railway dashboard or CLI

### Render
- Environment tab in dashboard

## Troubleshooting

### Common Issues:
1. **Import Errors**: Make sure all `__init__.py` files are present
2. **Database Issues**: SQLite works on Vercel, but consider PostgreSQL for production
3. **Static Files**: Ensure static files are properly referenced
4. **Port Issues**: Use `$PORT` environment variable for dynamic ports

### Logs:
- Vercel: Check function logs in dashboard
- Railway: Use `railway logs`
- Render: Check deployment logs

## Production Considerations

1. **Database**: Consider PostgreSQL for production
2. **Caching**: Add Redis for better performance
3. **Monitoring**: Set up error tracking (Sentry)
4. **CDN**: Vercel provides global CDN automatically
