import io
from pathlib import Path
from typing import Any

from flask import Flask, jsonify, render_template, request
from PIL import Image, UnidentifiedImageError
import timm
import torch

from disease_guide import COCONUT_GENERAL_INFO, build_chat_reply, get_diagnosis_advice

MODEL_ID = "hf-hub:ixrbhii/coconut-disease-convnext"
BASE_DIR = Path(__file__).resolve().parent

app = Flask(
    __name__,
    static_folder=str(BASE_DIR / "static"),
    template_folder=str(BASE_DIR / "static"),
)
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 0

state: dict[str, Any] = {
    "model": None,
    "transform": None,
    "labels": [],
    "device": "cpu",
    "load_error": None,
}


def load_model() -> None:
    """Load the pretrained ConvNeXt coconut disease model and transform."""
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = timm.create_model(MODEL_ID, pretrained=True).eval().to(device)
    cfg = timm.data.resolve_data_config({}, model=model)
    transform = timm.data.create_transform(**cfg)
    labels = list(model.pretrained_cfg.get("label_names") or [])

    state["model"] = model
    state["transform"] = transform
    state["labels"] = labels
    state["device"] = device
    state["load_error"] = None


try:
    load_model()
except Exception as exc:
    state["load_error"] = str(exc)


@app.after_request
def add_no_cache_headers(response):
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/health")
def health():
    return jsonify(
        {
            "status": "ok" if state["model"] is not None else "error",
            "model_id": MODEL_ID,
            "device": state["device"],
            "labels": state["labels"],
            "error": state["load_error"],
        }
    )


def _predict_single_image(file) -> tuple[dict[str, Any], int]:
    """Run coconut disease prediction on a single uploaded FileStorage object."""
    if not file or not file.filename:
        return {"detail": "Please select an image file."}, 400

    if file.mimetype and not file.mimetype.startswith("image/"):
        return {"detail": f"{file.filename}: Please upload a valid image file."}, 400

    raw_bytes = file.read()
    if not raw_bytes:
        return {"detail": f"{file.filename}: Uploaded file is empty."}, 400

    try:
        image = Image.open(io.BytesIO(raw_bytes)).convert("RGB")
    except (UnidentifiedImageError, OSError):
        return {"detail": f"{file.filename}: Could not decode image file."}, 400

    tensor = state["transform"](image).unsqueeze(0).to(state["device"])
    with torch.inference_mode():
        probs = state["model"](tensor).softmax(-1)[0].cpu()

    labels = state["labels"] or [f"Class {idx}" for idx in range(probs.shape[0])]
    ranked_indices = probs.argsort(descending=True).tolist()

    top1_prob = float(probs[ranked_indices[0]])
    top2_prob = float(probs[ranked_indices[1]]) if len(ranked_indices) > 1 else 0.0
    is_uncertain = top1_prob < 0.45 or (top1_prob < 0.65 and (top1_prob - top2_prob) < 0.08)

    if is_uncertain:
        return (
            {
                "status": "unable_to_analyze",
                "message": "Unable to analyze — this image does not appear to be a clear coconut leaf.",
                "filename": file.filename,
                "width": image.width,
                "height": image.height,
                "top_confidence": f"{100 * top1_prob:.1f} %",
                "top_predictions": [],
                "all_predictions": [],
            },
            200,
        )

    top_predictions = [
        {
            "label": labels[idx],
            "probability": float(probs[idx]),
            "percentage": f"{100 * float(probs[idx]):.1f} %",
        }
        for idx in ranked_indices[:3]
    ]

    all_predictions = [
        {
            "label": labels[idx],
            "probability": float(probs[idx]),
            "percentage": f"{100 * float(probs[idx]):.1f} %",
        }
        for idx in ranked_indices
    ]

    top_label = top_predictions[0]["label"]
    advice = get_diagnosis_advice(top_label)

    return (
        {
            "status": "ok",
            "filename": file.filename,
            "width": image.width,
            "height": image.height,
            "top_predictions": top_predictions,
            "all_predictions": all_predictions,
            "advice": advice,
            "coconut_tip": COCONUT_GENERAL_INFO["points"][0],
        },
        200,
    )


@app.post("/api/predict")
def predict():
    if state["model"] is None or state["transform"] is None:
        detail = state["load_error"] or "Model is not loaded."
        return jsonify({"detail": detail}), 503

    files = request.files.getlist("files")
    if not files and "file" in request.files:
        files = [request.files["file"]]

    if not files:
        return jsonify({"detail": "No file part in the request."}), 400

    if len(files) == 1:
        result, status_code = _predict_single_image(files[0])
        return jsonify(result), status_code

    results = []
    for f in files:
        res, code = _predict_single_image(f)
        if code != 200:
            return jsonify(res), code
        results.append(res)

    return jsonify({"status": "batch", "results": results}), 200


@app.post("/api/chat")
def chat():
    payload = request.get_json(silent=True) or {}
    message = str(payload.get("message") or "").strip()
    last_label = payload.get("last_label")

    if not message:
        return jsonify({"detail": "Please enter a message."}), 400

    reply = build_chat_reply(message, last_label=last_label)
    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
