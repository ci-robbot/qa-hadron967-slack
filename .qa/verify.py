import sys, json, os
expect = sys.argv[1]
posts = [json.loads(l) for l in open("/tmp/posts.jsonl")] if os.path.exists("/tmp/posts.jsonl") else []
print("QA expect=%s posts=%d" % (expect, len(posts)))
for p in posts:
    print("QA POST", p["path"], p["ctype"]); print("QA BODY", json.dumps(json.loads(p["body"]), indent=1))
