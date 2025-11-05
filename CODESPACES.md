# Using GitHub Codespaces

The easiest way to run the web interface is through **GitHub Codespaces** - a cloud-based development environment that runs in your browser!

## Quick Start with Codespaces

### Step 1: Push to GitHub

If you haven't already, push your code to GitHub:

```bash
git init
git add .
git commit -m "Add AI Agent with web interface"
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

### Step 2: Open in Codespaces

1. Go to your GitHub repository
2. Click the green **"Code"** button
3. Select the **"Codespaces"** tab
4. Click **"Create codespace on main"**

### Step 3: Start the Web Server

Once Codespaces opens, run:

```bash
python3 web_app.py
```

### Step 4: Access the Web Interface

1. Codespaces will automatically detect the web server on port 5000
2. A popup will appear asking if you want to open the port
3. Click **"Open in Browser"** or use the "Ports" tab
4. The web interface will open in a new tab!

## What You Get

- ✅ **No local setup needed** - Everything runs in the cloud
- ✅ **Accessible from anywhere** - Works on any device with a browser
- ✅ **Pre-configured environment** - All dependencies installed automatically
- ✅ **Port forwarding** - Automatic port forwarding to your browser
- ✅ **Free tier available** - 60 hours/month free for personal accounts

## Features

The Codespaces environment includes:
- Python 3.11 pre-installed
- All dependencies from `requirements.txt` automatically installed
- Port 5000 automatically forwarded
- Web interface accessible via browser

## Alternative: Run Locally

If you prefer to run locally, you can:

1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
   cd YOUR_REPO
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the web server:
   ```bash
   python3 web_app.py
   ```

4. Open http://localhost:5000 in your browser

## Troubleshooting

**Codespaces not starting?**
- Check that you have Codespaces enabled in your GitHub account settings
- Ensure you're using a repository (not a gist or fork)

**Port not forwarding?**
- Check the "Ports" tab in Codespaces
- Make sure port 5000 is set to "Public" or "Private"
- Click the globe icon to open in browser

**Server not starting?**
- Check the terminal for error messages
- Verify all dependencies are installed: `pip install -r requirements.txt`
- Try: `python3 -m flask run --host=0.0.0.0 --port=5000`

## Next Steps

- Create custom workflows in the web interface
- Use the agent from any device via Codespaces
- Share your repository with others - they can use Codespaces too!

