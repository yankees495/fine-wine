# 🚀 Quick Deployment Checklist

## ☑️ Step-by-Step (10 minutes total)

### Part 1: GitHub (3 minutes)

```
┌─────────────────────────────────────────┐
│  1. Run git setup script               │
│     ./git-setup.sh                      │
└─────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────┐
│  2. Go to github.com/new                │
│     - Name: fwgs-wine-finder            │
│     - Private ✓                         │
│     - Click "Create repository"         │
└─────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────┐
│  3. Copy the commands GitHub shows you  │
│     (looks like this:)                  │
│                                         │
│  git remote add origin https://...     │
│  git branch -M main                     │
│  git push -u origin main                │
└─────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────┐
│  4. Paste and run those commands        │
│     in your terminal                    │
└─────────────────────────────────────────┘
              ↓
         ✅ Code on GitHub!
```

### Part 2: Render Deployment (5 minutes)

```
┌─────────────────────────────────────────┐
│  1. Go to render.com                    │
│     - Click "Get Started"               │
│     - Sign up with GitHub               │
└─────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────┐
│  2. New Web Service                     │
│     - Click "New +"                     │
│     - Click "Web Service"               │
│     - Connect GitHub repo               │
└─────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────┐
│  3. Configure (use these exactly):      │
│                                         │
│  Name: fwgs-wine-finder                 │
│  Runtime: Python 3                      │
│  Build Command:                         │
│    pip install -r requirements.txt      │
│  Start Command:                         │
│    gunicorn app:app                     │
│  Instance Type: Free                    │
└─────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────┐
│  4. Click "Create Web Service"          │
│     - Wait 2-3 minutes                  │
│     - Watch the logs build              │
└─────────────────────────────────────────┘
              ↓
         ✅ App is LIVE!
```

### Part 3: First Use (2 minutes)

```
┌─────────────────────────────────────────┐
│  1. Click your app URL                  │
│     (looks like: yourapp.onrender.com)  │
└─────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────┐
│  2. Go to Settings tab                  │
│     Click "Refresh Wine Database"       │
│     Wait ~3 minutes                     │
└─────────────────────────────────────────┘
              ↓
┌─────────────────────────────────────────┐
│  3. Try Wine Party Planner              │
│     - 13 people                         │
│     - $10-50 budget                     │
│     - 90+ rating                        │
│     - Click "Get Recommendations"       │
└─────────────────────────────────────────┘
              ↓
      🍷 Perfect wines found!
```

---

## 🔧 Common Issues & Fixes

### Issue: "Build failed"
```bash
# Fix: Check requirements.txt exists
ls requirements.txt

# Should show these files:
requirements.txt
Procfile
app.py
```

### Issue: "502 Bad Gateway"
```
This means app is starting up.
Wait 30 seconds and refresh.
```

### Issue: "App keeps sleeping"
```
Free tier sleeps after 15min inactivity.
First request wakes it (takes 30sec).
Upgrade to $7/mo for always-on.
```

### Issue: "Database resets"
```
Free tier doesn't persist SQLite.
Solutions:
1. Re-run "Refresh Database" after restarts
2. Upgrade to persistent disk
3. Use PostgreSQL (also free on Render)
```

---

## 📊 What You Get

**Free Tier Limits:**
- 750 hours/month (enough for personal use)
- Sleeps after 15 min inactivity
- 512 MB RAM
- Shared CPU
- No persistent disk

**Enough for:**
- ✅ Personal use
- ✅ Small wine parties
- ✅ Testing Signal Ridge features
- ✅ Sharing with 5-10 friends

**Not enough for:**
- ❌ High traffic
- ❌ Always-on service
- ❌ Large database (1000+ wines cached)

**Upgrade ($7/mo) gets you:**
- Always-on (no sleep)
- 2 GB RAM
- Persistent disk
- Better performance

---

## 🎯 Success Checklist

- [ ] Code pushed to GitHub
- [ ] Render service created
- [ ] Build succeeded (green checkmark)
- [ ] App URL works
- [ ] Database refreshed
- [ ] Wine search works
- [ ] Wine party planner works

---

## 🔗 Useful Links

- **Your Render Dashboard**: https://dashboard.render.com
- **Render Docs**: https://render.com/docs/web-services
- **GitHub Repo**: https://github.com/YOUR-USERNAME/fwgs-wine-finder

---

## 💡 Pro Tips

1. **Bookmark your app URL** - you'll use it a lot
2. **Star your GitHub repo** - easy to find later
3. **Pin Render dashboard** - monitor deployments
4. **Set up auto-deploy** - Render does this by default
5. **Check logs** - if something breaks, logs tell you why

---

Ready to deploy? Start with `./git-setup.sh` and follow the checklist! 🚀
