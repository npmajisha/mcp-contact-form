# Contact Form MCP Server (Python)

## Setup

Install uv if you don't have it:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Run

**HTTP mode:**
```bash
uv run server.py
```
Server runs on http://localhost:3002/mcp

**Stdio mode:**
```bash
uv run server.py --stdio
```

uv automatically creates a virtual environment and installs dependencies!

## Files

- `server.py` - MCP server with inline dependencies (uv script)
- `form.html` - Contact form UI (loaded by server)

## Test with basic-host

```bash
# In another terminal, start basic-host with custom server URL
cd ../ext-apps/examples/basic-host
SERVERS='["http://localhost:3002/mcp"]' npm start
```

Open http://localhost:8080
