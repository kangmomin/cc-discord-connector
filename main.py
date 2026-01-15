from js import Response, fetch
import json

# 상태 저장 변수
state = {"status": "IDLE", "content": ""}

# env 인자를 반드시 추가해야 합니다!
async def on_fetch(request, env): 
    global state
    url = request.url
    method = request.method

    # 1. Claude가 상태를 업데이트하거나 신호를 확인할 때
    if "/status" in url:
        if method == "POST":
            try:
                data = await request.json()
                state["status"] = data.get("status", "IDLE")
                state["content"] = data.get("content", "")
                return Response.new(json.dumps({"msg": "updated"}), headers={"Content-Type": "application/json"})
            except:
                return Response.new("Invalid JSON", status=400)
        else:
            return Response.new(json.dumps(state), headers={"Content-Type": "application/json"})

    # 2. Discord Webhook 호출 전용
    if "/notify" in url and method == "POST":
        data = await request.json()
        webhook_url = "https://discord.com/api/webhooks/1460911917756453029/Go8qEzMnjTHUhTLQ62GADlwi9sW9puJdl_4MEE4GLc7tjkihsuVdQFcIw8c-DRh2hACz"
        
        # Cloudflare fetch 사용 시 headers와 body 설정
        await fetch(webhook_url, {
            "method": "POST",
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps(data)
        })
        return Response.new("ok")

    return Response.new("Claude-Discord Bridge is Running")