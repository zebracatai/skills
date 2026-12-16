# Security policy

## Supported versions

Security fixes go into the latest release on `main`. Please update to it before reporting.

## Report a vulnerability

Email **support@zebracat.ai** with "Security" in the subject line. Please do not open a public issue for a vulnerability.

Tell us:

- the file, skill or MCP tool the problem is in
- the steps to reproduce it
- what someone could do with it

Never send a real API key or access token. Replace it with a placeholder.

## What this covers

- The files in this repository: the skills, the plugin manifests, the client configs and the scripts.
- The hosted MCP server at `https://mcp.zebracat.ai/mcp` and the public API at `https://api.zebracat.ai`.

Report problems in the `zebracat` command line tool the same way. Its code is in [zebracatai/zebracat-cli](https://github.com/zebracatai/zebracat-cli).

## If a key leaks

Delete the key on the Developers page of your Zebracat account and create a new one. If you signed in over MCP, remove the Zebracat connection in your AI client and sign in again.
