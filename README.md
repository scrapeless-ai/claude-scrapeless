<p align="center">
  <a href="https://app.scrapeless.com/passport/register?utm_source=github&amp;utm_medium=referral&amp;utm_campaign=claude-scrapeless&amp;utm_content=repository-readme"><img src="assets/banner.png" alt="Claude and Scrapeless" width="100%" /></a>
</p>

# Use Scrapeless in Claude

Read a webpage in Claude Desktop with Scrapeless MCP, or save its Markdown to a file from Claude Code CLI with the Scrapeless CLI.

**[$5 free credits · No credit card required → Sign up](https://app.scrapeless.com/passport/register?utm_source=github&utm_medium=referral&utm_campaign=claude-scrapeless&utm_content=repository-readme)**

<p align="center">
  <a href="https://app.scrapeless.com/passport/register?utm_source=github&amp;utm_medium=referral&amp;utm_campaign=claude-scrapeless&amp;utm_content=repository-readme"><img src="assets/start-free.png" alt="Get started with Scrapeless" width="161" height="28" /></a>
  <a href="https://www.scrapeless.com/en/blog?utm_source=github&amp;utm_medium=referral&amp;utm_campaign=claude-scrapeless&amp;utm_content=repository-readme"><img src="assets/blog.png" alt="Read the Scrapeless blog" width="168" height="28" /></a>
  <a href="https://x.com/Scrapelessteam?utm_source=github&amp;utm_medium=referral&amp;utm_campaign=claude-scrapeless&amp;utm_content=repository-readme"><img src="assets/x.png" alt="Scrapeless on X" width="140" height="28" /></a>
  <a href="https://www.linkedin.com/company/scrapeless/?utm_source=github&amp;utm_medium=referral&amp;utm_campaign=claude-scrapeless&amp;utm_content=repository-readme"><img src="assets/linkedin.png" alt="Scrapeless on LinkedIn" width="190" height="28" /></a>
</p>

[Desktop](#desktop) · [Terminal](#terminal) · [Troubleshooting](#troubleshooting)

| Client | Choose a setup method | First result |
| --- | --- | --- |
| Claude Desktop (local stdio MCP) | [Setup prompt](guides/setup-prompts.md#desktop) or [manual configuration](#desktop) | Page text in chat |
| Claude Code CLI | [Setup prompt for the global CLI](guides/setup-prompts.md#terminal) or [manual project-local installation](#terminal) | A Markdown file in your working directory |

Sign in to your Claude client. In the [Scrapeless dashboard](https://app.scrapeless.com/?utm_source=github&utm_medium=referral&utm_campaign=claude-scrapeless&utm_content=repository-readme), open **Settings → API Key Management** and copy or create a key for an account with Web Unlocker access and credits. For the setup prompts or CLI environment steps, save only the key in a private file named `scrapeless-key.txt` in your home directory.

## Desktop

Install and sign in to [Claude Desktop](https://claude.com/download). Install Node.js 22 or later with npm and npx on the computer running the desktop app. The app launches `npx -y scrapeless-mcp-server` and downloads the package on first use. To configure MCP manually:

1. Open **Settings → Developer → Edit Config** in Claude Desktop. On macOS the file is usually `~/Library/Application Support/Claude/claude_desktop_config.json`. On Windows it is `%APPDATA%\Claude\claude_desktop_config.json`.
2. Merge the Scrapeless entry from [the example](examples/claude-mcp.example.json) into your private configuration. Replace `YOUR_SCRAPELESS_API_KEY` there and preserve your other settings.

```json
{
  "mcpServers": {
    "scrapeless": {
      "command": "npx",
      "args": [
        "-y",
        "scrapeless-mcp-server"
      ],
      "env": {
        "SCRAPELESS_API_KEY": "YOUR_SCRAPELESS_API_KEY"
      }
    }
  }
}
```

Save the JSON and fully quit Claude Desktop (⌘Q on macOS or Quit from the system tray on Windows). Reopen it, allow time for the first npm download, then open **Customize → Connectors → scrapeless**. Look for **Scrape markdown** in the tools list. Send this in a new desktop chat:

```text
Use the Scrapeless MCP scrape_markdown tool to read https://www.scrapeless.com/en.
Quote one short English sentence or heading from the returned page.
```

Check the tool name, requested URL and quoted text. In the recorded Claude Desktop run, the tool returned a heading from the Scrapeless homepage.

![Claude Desktop result from the scrape_markdown call](assets/desktop-result.png)

## Terminal

Install Node.js 22 or later with npm. In a terminal, clone this repository and install the client and example:

```sh
git clone https://github.com/scrapeless-ai/claude-scrapeless.git
cd claude-scrapeless
npm install -g @anthropic-ai/claude-code
npm ci
npm run cli-version
```

The example pins Scrapeless CLI 0.1.1. It runs from this checkout through npm. The coding client starts with `claude`. On first launch, complete its sign-in.

### Authenticate the CLI

The CLI checks credentials in this order: the saved CLI key, `SCRAPELESS_API_TOKEN`, then `SCRAPELESS_API_KEY`. Run `npm exec -- scrapeless config path` to locate the active configuration.

To use your saved key, run `npm run auth-status`. To use `scrapeless-key.txt` from your home directory, make sure there is no saved CLI key and `SCRAPELESS_API_TOKEN` is unset. Use the block for your shell in the terminal where you will start Claude Code CLI.

**macOS or Linux (Bash/Zsh)**

```sh
export SCRAPELESS_API_KEY="$(cat "$HOME/scrapeless-key.txt")"
npm run auth-status
```

**Windows (PowerShell)**

```powershell
$env:SCRAPELESS_API_KEY = (Get-Content -Raw -LiteralPath (Join-Path $HOME 'scrapeless-key.txt')).Trim()
npm run auth-status
```

`Account status: active` confirms the account associated with the effective credential is active. Start `claude` in this same terminal and directory.

### Save and inspect a page

Send this in the terminal client's chat:

```text
Run npm run read-page in this checkout. If the command succeeds, open page.md
and quote one short heading from the saved page. If it fails, report the error.
```

To save the Scrapeless homepage from the terminal, run this in the cloned repository:

```sh
npm run read-page
```

A successful run writes or replaces `page.md` in the checkout. Open it and compare its contents with the client's quote. The recorded Claude Code CLI run returned “The web infrastructure layer for AI”. The live page can change.

![Claude Code CLI reporting the CLI version and a heading from the returned Markdown](assets/cli-result.png)

To read a different page or keep a previous result, supply your own URL and output filename:

```sh
npm exec -- scrapeless unlock https://example.com --type markdown --output example.md
```

### Call MCP tools from Claude Code CLI

Copy [the server example](examples/claude-mcp.example.json) to `scrapeless-mcp.json` in your home directory, outside this repository. Replace the placeholder in that private copy with your key. From the repository folder, start a new session using this file:

```sh
claude --strict-mcp-config --mcp-config "$HOME/scrapeless-mcp.json"
```

This command loads only the servers in that file for the session. Enter `/mcp`, check that `scrapeless` is connected, then send the desktop verification prompt above.

## Other Scrapeless operations

| Task | MCP tools | Scrapeless CLI |
| --- | --- | --- |
| Read one page | `scrape_markdown`, `scrape_html`, `scrape_screenshot` | `unlock` |
| Collect linked pages | `crawl_start`, then `crawl_result` with the returned task ID | `crawl` |
| Search Google | `google_search` | `scraping-api google-search` |
| Ask an AI platform a question | `ai_scraper` | `ai` |
| Inspect an interactive page | `browser_click`, `browser_get_text` in a browser session | `browser open`, then `browser snapshot` |

For CLI arguments, run `npm exec -- scrapeless <command> --help`, replacing `<command>` with an entry above.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Desktop cannot find or start the server | Check that the JSON parses and the file ends in `.json`. If the server cannot launch, check that the desktop app can find `npx`. Fully quit and reopen the app after changing the file or PATH. |
| The CLI reports a different account or rejects the key | A saved CLI credential takes precedence over environment variables. Check the selected configuration with `npm exec -- scrapeless config path` and update the saved credential if needed. |
| The client cannot run the npm script | Start it from the checkout containing `package.json`, run `npm ci`, and confirm `npm run cli-version` works in the same terminal. |
| The file contains old text after an error | Check that the latest command exited successfully before quoting the file. Select a new output filename when comparing runs. |

## Related projects

- [Scrapeless CLI](https://github.com/scrapeless-ai/scrapeless-cli?utm_source=github&utm_medium=referral&utm_campaign=claude-scrapeless&utm_content=repository-readme) implements the terminal commands used here.
- [Scrapeless MCP server](https://github.com/scrapeless-ai/scrapeless-mcp-server?utm_source=github&utm_medium=referral&utm_campaign=claude-scrapeless&utm_content=repository-readme) provides the tools used by the client.

## Learn more

- Companion tutorials on Feishu (document access required)
  - [Claude Desktop setup guide](https://vei5obrkxv.feishu.cn/wiki/RiHkwGtqfixzUOkaAR7cXMomnGb)
  - [Claude Code CLI setup guide](https://vei5obrkxv.feishu.cn/wiki/FCEEwftjEiSFz1kGQv2c16zGnHg)
- [MCP tools by product](https://docs.scrapeless.com/en/docs/developer-tools/scrapeless-mcp/tools-by-product/?utm_source=github&utm_medium=referral&utm_campaign=claude-scrapeless&utm_content=repository-readme)
- [Scrapeless CLI reference](https://docs.scrapeless.com/en/docs/developer-tools/cli/?utm_source=github&utm_medium=referral&utm_campaign=claude-scrapeless&utm_content=repository-readme)

## Blog example: Compare headphone offers with Claude Code and Scrapeless

A Google Shopping card showed black Sony WH-1000XM5 headphones for $99. An Amazon search result showed the same model and color for $199.95. In the blog, we used Scrapeless from the Claude Code terminal to check what those prices meant. The condition field showed that the $99 eBay offer was pre-owned. The $199.95 offer matched the model and color, but its product detail response returned empty price and availability fields.

Replay the comparison from the repository root with Python 3.9 or later. These commands read saved results and run offline without an API key.

```sh
cd examples/headphone-price-comparison
python3 report.py shopping
python3 report.py amazon
```

The [Google Shopping sample](examples/headphone-price-comparison/snapshot/shopping.json) shows the merchant and condition. The [Amazon search sample](examples/headphone-price-comparison/snapshot/amazon.json) shows the listed price and the Amazon Standard Identification Number (ASIN), which you can match to the [product detail sample](examples/headphone-price-comparison/snapshot/detail.json). The files contain selected offers and fields from the recorded run.

## Contact us

For setup issues, open an issue in this repository with the client, operating system, command and sanitized error. For account questions, use the [Scrapeless dashboard](https://app.scrapeless.com/?utm_source=github&utm_medium=referral&utm_campaign=claude-scrapeless&utm_content=repository-readme).

## License

[MIT](LICENSE)
