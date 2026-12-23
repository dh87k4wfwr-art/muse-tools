#!/usr/bin/env python3
"""Keenable keyless web search and page fetch helper.

Uses the public REST endpoints documented at https://docs.keenable.ai
No account or API key is required for the public tier.
"""
import argparse
import json
import sys
import urllib.error
import urllib.request

BASE = "https://api.keenable.ai"
TITLE = "Muse personal agent"


def post(path, payload):
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "X-Keenable-Title": TITLE,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        print(json.dumps({"error": {"status": e.code, "body": body}}, ensure_ascii=False))
        raise SystemExit(1)


def main():
    parser = argparse.ArgumentParser(description="Keenable search/fetch")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_search = sub.add_parser("search", help="Search the web")
    p_search.add_argument("query")
    p_search.add_argument("--max-results", type=int, default=5)
    p_search.add_argument("--snippet-max-length", type=int, default=300)

    p_fetch = sub.add_parser("fetch", help="Fetch page(s) as markdown")
    p_fetch.add_argument("urls", nargs="+")
    p_fetch.add_argument("--prompt", default=None)

    args = parser.parse_args()

    if args.cmd == "search":
        result = post("/v1/search/public", {
            "query": args.query,
            "max_results": args.max_results,
            "snippet_max_length": args.snippet_max_length,
        })
    else:
        payload = {"urls": args.urls[:10]}
        if args.prompt:
            payload["content"] = {"prompt": args.prompt}
        result = post("/v1/fetch/public", payload)

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
