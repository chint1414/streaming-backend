import azure.functions as func
import datetime
import json
import logging
import uuid

app = func.FunctionApp()

_MESSAGES = []


@app.route(route="message", methods=["POST"], auth_level=func.AuthLevel.ANONYMOUS)
def post_message(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Processing POST /message request.")

    try:
        payload = req.get_json()
    except ValueError:
        return func.HttpResponse(
            "Invalid JSON body.",
            status_code=400,
        )

    content = payload.get("content") if isinstance(payload, dict) else None
    username = payload.get("username") if isinstance(payload, dict) else None

    if not content:
        return func.HttpResponse(
            "Missing required field: content.",
            status_code=400,
        )

    message = {
        "id": str(uuid.uuid4()),
        "content": content,
        "username": username,
        "timestamp": datetime.datetime.utcnow().replace(tzinfo=datetime.timezone.utc).isoformat(),
    }
    _MESSAGES.append(message)

    return func.HttpResponse(
        json.dumps(message),
        status_code=201,
        mimetype="application/json",
    )


@app.route(route="messages", methods=["GET"], auth_level=func.AuthLevel.ANONYMOUS)
def get_messages(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Processing GET /messages request.")

    return func.HttpResponse(
        json.dumps(_MESSAGES),
        status_code=200,
        mimetype="application/json",
    )


@app.route(route="health", methods=["GET"], auth_level=func.AuthLevel.ANONYMOUS)
def health(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Processing GET /health request.")

    return func.HttpResponse("Healthy", status_code=200)