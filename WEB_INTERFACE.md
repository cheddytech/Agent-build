# Web Interface Guide

## Accessing the Web Interface

The AI Agent now has a beautiful web interface! Here's how to use it:

### Starting the Server

```bash
python3 web_app.py
```

The server will start and you'll see:
```
🤖 AI Agent Web Interface
============================================================

Starting server...
Access the web interface at: http://localhost:5000
```

### Accessing the Website

**Local Access:**
- Open your web browser
- Go to: **http://localhost:5000**

**Network Access (from other devices):**
- The server runs on `0.0.0.0:5000`, so it's accessible from your local network
- Find your computer's IP address:
  ```bash
  # On macOS/Linux:
  ifconfig | grep "inet " | grep -v 127.0.0.1
  
  # Or:
  ipconfig getifaddr en0  # macOS
  ```
- Access from other devices on the same network: `http://YOUR_IP:5000`

### Features

The web interface provides:

1. **Tool Browser** - View all available tools and their descriptions
2. **Workflow Selector** - Choose from existing workflow files
3. **Workflow Editor** - Paste or edit JSON workflows directly
4. **Execution** - Run workflows with one click
5. **Results Viewer** - See detailed execution results in real-time

### Usage

1. **View Tools**: Click "Refresh Tools" to see all available tools
2. **Select Workflow**: Choose a workflow from the dropdown or paste JSON
3. **Execute**: Click "Execute Workflow" or "Run Example"
4. **View Results**: See execution results in the results panel below

### Stopping the Server

Press `CTRL+C` in the terminal where the server is running.

### Troubleshooting

**Port already in use?**
```bash
# Kill process on port 5000
lsof -ti:5000 | xargs kill -9

# Or change the port in web_app.py:
app.run(debug=True, host='0.0.0.0', port=8080)  # Use port 8080 instead
```

**Can't access from other devices?**
- Check firewall settings
- Ensure you're on the same network
- Try accessing with your computer's IP instead of localhost

**Server not starting?**
- Make sure Flask is installed: `pip3 install flask`
- Check for errors in the terminal output
- Verify all dependencies are installed: `pip3 install -r requirements.txt`

