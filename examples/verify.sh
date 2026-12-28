#!/bin/sh
# Verify one email address through the MCP server.
# First: export DOMAILFIX_API_KEY="your key" (create one at https://domailfix.com/account)
curl -s https://domailfix.achivix.com/mcp \
  -H "Authorization: Bearer $DOMAILFIX_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"verify_email","arguments":{"email":"support@domailfix.com"}}}'
