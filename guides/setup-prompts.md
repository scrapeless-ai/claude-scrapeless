# Configure Scrapeless from a local Claude session

Sign in to your client and get a Scrapeless API key with Web Unlocker access. Save only the key in a plain-text file named `scrapeless-key.txt` in your home directory. Replace `/absolute/path/to/scrapeless-key.txt` in the selected prompt with its absolute path. Only paste the prompt into a local session that can access that file.

## Desktop

Open a local Claude Desktop chat. Use the **Code** tab in Claude Desktop, select **This computer**, and replace the configuration-file placeholder with the path from **Settings → Developer → Edit Config**. Send:

```text
Configure the local Scrapeless MCP server for my Claude Desktop app.
1. Read my Scrapeless API key from /absolute/path/to/scrapeless-key.txt and check that node and npx are available locally.
2. Open /path/to/claude_desktop_config.json. Add or update mcpServers.scrapeless with command npx, args ["-y", "scrapeless-mcp-server"], and the key under env.SCRAPELESS_API_KEY.
3. Preserve the other servers and settings, and validate the JSON. Report the result and remind me to fully quit and reopen Claude Desktop, then check the tools in Customize → Connectors.
Read and write the key locally inside a script. Never print the key, private paths or the full configuration. Reply in English.
```

Restart the app, then run the [desktop page check](../README.md#desktop).

## Terminal

This option installs the global Scrapeless CLI and stores its credential in the active CLI configuration. Install Node.js 22+ and Claude Code CLI, then start `claude` in the terminal. Leave `MCP_SETUP=no` for shell commands alone, or change it to `yes` to configure the MCP server as well.

```text
Set up Scrapeless CLI in the local environment used by this Claude Code session. MCP_SETUP=no.
1. Check for Node.js 22 or later and npm. If Scrapeless CLI is missing, run npm install -g scrapeless.
2. Read my Scrapeless API key from /absolute/path/to/scrapeless-key.txt and save it locally with scrapeless config set api_token.
3. Run scrapeless --version and scrapeless auth status. Report the actual version and account status.
4. Only if MCP_SETUP=yes, create or update scrapeless-mcp.json in my home directory. Set mcpServers.scrapeless to command npx, args ["-y", "scrapeless-mcp-server"], and the same key under env.SCRAPELESS_API_KEY. Preserve other settings and tell me how to load the MCP server in a new session.
Use a local script to handle the credential without printing it. Use the active Scrapeless configuration path, including SCRAPELESS_CONFIG_PATH when set. Filter auth status locally to the account status line. Keep my key, private paths, balance, and full configuration out of chat, terminal output, and logs. Reply in English.
```

Once the account is active, send this in the same session:

```text
Run scrapeless unlock https://www.scrapeless.com/en --type markdown --output page.md.
If it succeeds, open page.md and quote one heading from the saved text.
```

The [terminal guide](../README.md#terminal) also includes a project-local install and the steps for opening a fresh MCP session.
