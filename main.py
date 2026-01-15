from js import Response, fetch
import json

# 간단한 상태 저장을 위한 글로벌 변수 (Workers 인스턴스가 살아있는 동안 유지)
# 실제 운영 시에는 Cloudflare KV(무료 DB) 연동을 추천하지만, 시작은 이렇게 합니다.
state = {"status": "IDLE", "content": ""}

async def on_fetch(request):
    global state
    url = request.url
    method = request.method

    # 1. Claude가 상태를 업데이트하거나 신호를 확인할 때
    if "/status" in url:
        if method == "POST": # 상태 변경 (Claude나 Discord가 호출)
            data = await request.json()
            state["status"] = data.get("status", "IDLE")
            state["content"] = data.get("content", "")
            return Response.new(json.dumps({"msg": "updated"}), mimetype="application/json")
        else: # 상태 확인 (Claude가 루프 돌며 호출)
            return Response.new(json.dumps(state), mimetype="application/json")

    # 2. Discord Webhook 호출 전용 (보안을 위해 서버에서 처리)
    if "/notify" in url and method == "POST":
        data = await request.json()
        # Discord Webhook 주소를 여기에 넣으세요
        webhook_url = "https://discord.com/api/webhooks/1460911917756453029/Go8qEzMnjTHUhTLQ62GADlwi9sW9puJdl_4MEE4GLc7tjkihsuVdQFcIw8c-DRh2hACz"
        await fetch(webhook_url, method="POST", 
            headers={"Content-Type": "application/json"},
            body=json.dumps(data))
        return Response.new("ok")

    return Response.new("Claude-Discord Bridge is Running")