def run(payload):
    return {"service": "ops-docker-remediator", "ok": True, "items": len(payload)}
