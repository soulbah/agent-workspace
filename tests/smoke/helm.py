"""Probe the disposable synthetic SBX route. Run only inside its guest."""

import json
import urllib.request


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("Unexpected gateway redirect")


gateway = urllib.request.build_opener(NoRedirect)
endpoint = "http://mcp-gateway.docker.internal/mcp"
headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}


def call(number, method, params):
    request = {"jsonrpc": "2.0", "method": method, "params": params}
    if number is not None:
        request["id"] = number
    data = json.dumps(request).encode()
    with gateway.open(urllib.request.Request(endpoint, data, headers), timeout=70) as response:
        if number == 1 and response.headers.get("Mcp-Session-Id"):
            headers["Mcp-Session-Id"] = response.headers["Mcp-Session-Id"]
        if number is None:
            return
        if response.headers.get_content_type() == "text/event-stream":
            message = json.loads(next(line[5:] for line in response if line.startswith(b"data:")))
        else:
            message = json.load(response)
        if message.get("id") != number or "result" not in message:
            raise RuntimeError(f"Unexpected reply to {method}")
        return message["result"]


def diff(number, **arguments):
    return call(number, "tools/call", {"name": "helm_diff", "arguments": arguments})


info = call(1, "initialize", {
    "protocolVersion": "2025-06-18", "capabilities": {},
    "clientInfo": {"name": "fixture-check", "version": "1"},
})
headers["MCP-Protocol-Version"] = info["protocolVersion"]
call(None, "notifications/initialized", {})
for number, args in enumerate([
    {"target": "other"},
    {"target": "synthetic", "source": "local"},
    {"target": "synthetic", "commit": "a" * 40},
], 2):
    result = diff(number, **args)
    if result.get("isError") is not True or result["content"][0]["text"] != "The requested tool call was not permitted.":
        raise RuntimeError(f"Missing policy denial for case {number}")

allowed = diff(5, target="synthetic")
if allowed.get("isError") or allowed["structuredContent"]["changed"] is not True:
    raise RuntimeError("Positive control failed")
print("SBX gateway allowed the fixture and denied the wrong target, source and commit.")
