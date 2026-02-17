# Deployment Guide for FWGS Wine Finder

## Step 1: Push to GitHub

### First Time Git Setup
```bash
cd /path/to/your/fwgs-wine-finder
git init
git add .
git commit -m "Initial commit - FWGS Wine Finder"
```

### Create GitHub Repository
1. Go to https://github.com/new
2. Repository name: `fwgs-wine-finder`
3. Description: "Wine discovery app for Pennsylvania FWGS stores"
4. Make it **Private** (keeps your project private)
5. **Don't** initialize with README (you already have one)
6. Click "Create repository"

### Push to GitHub
```bash
# Replace YOUR-USERNAME with your GitHub username
git remote add origin https://github.com/YOUR-USERNAME/fwgs-wine-finder.git
git branch -M main
git push -u origin main
```

---

## Step 2: Deploy on Render (RECOMMENDED - Free Tier)

### Why Render?
- ✅ Free tier for hobby projects
- ✅ Built for Python/Flask
- ✅ Auto-deploys from GitHub
- ✅ Easy database hosting
- ✅ Takes 5 minutes

### Deployment Steps

1. **Sign Up for Render**
   - Go to https://render.com
   - Click "Get Started"
   - Sign up with GitHub (easiest)

2. **Create New Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub account if prompted
   - Select your `fwgs-wine-finder` repository
   - Click "Connect"

3. **Configure Service**
   - **Name**: `fwgs-wine-finder` (or whatever you want)
   - **Region**: Choose closest to you (US East/West)
   - **Branch**: `main`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Instance Type**: `Free`

4. **Click "Create Web Service"**

5. **Wait 2-3 minutes** for deployment

6. **Your app is live!** 
   - URL will be: `https://fwgs-wine-finder.onrender.com`
   - Click the URL to open your app

### First Time Setup After Deployment
1. Open your deployed app URL
2. Go to "Settings" tab
3. Click "Refresh Wine Database"
4. Wait 2-3 minutes
5. Start using it!

---

## Step 3: (Optional) Custom Domain

### On Render (Free)
1. In your web service, click "Settings"
2. Scroll to "Custom Domain"
3. Add your domain (e.g., `wines.yourdomain.com`)
4. Follow DNS instructions

---

## Alternative: Deploy on Railway

If Render doesn't work, try Railway:

1. Go to https://railway.app
2. Sign up with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Select `fwgs-wine-finder`
5. Railway auto-detects Python and deploys
6. Done!

---

## Troubleshooting

### "Build failed"
- Check `requirements.txt` has all dependencies
- Make sure `Procfile` exists
- Check Render logs for specific error

### "App crashes on startup"
- Check you pushed latest code to GitHub
- Verify `gunicorn app:app` command
- Check Render logs

### "Can't refresh database"
- This is normal on free tier (limited compute)
- Try refreshing in smaller batches
- Or run locally and export the .db file

### Database Persistence
On free tier, the SQLite database resets when the app restarts. For production:
1. Use Render's PostgreSQL (free tier available)
2. Or use a separate database service
3. Or store SQLite in a persistent volume

---

## Environment Variables (Optional)

If you want to add API keys or secrets later:

### On Render:
1. Go to your service dashboard
2. Click "Environment"
3. Add key-value pairs
4. Click "Save Changes"

---

## Updating Your App

Whenever you make changes:
```bash
git add .
git commit -m "Description of changes"
git push
```

Render auto-deploys from GitHub - your changes go live in ~2 minutes!

---

## Cost

**Everything is FREE on the free tier:**
- Render: Free (sleeps after 15 min of inactivity, wakes on request)
- Railway: Free ($5 credit/month)
- GitHub: Free for private repos

**Upgrade if you need:**
- Always-on (no sleep): $7/mo on Render
- More compute: $7-21/mo
- Custom domain: Free on both platforms

---

## Next Steps

1. Deploy to Render (follow steps above)
2. Test your live app
3. Share the URL with friends for your wine party!
4. Later: Add features, integrate with Signal Ridge

---

Need help? Check the logs in Render dashboard or Railway dashboard.
