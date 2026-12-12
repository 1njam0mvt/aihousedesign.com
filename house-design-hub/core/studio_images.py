"""Send user-requested image operations to Pollinations with a Quest-only server key."""
import base64
import io
import os
import warnings

import requests
from PIL import Image, ImageOps
from flask import Blueprint, Response, jsonify, request

pictures = Blueprint("pictures", __name__)
BASE = "https://gen.pollinations.ai"
MODES = {"generate": "Create an architectural visualization",
         "redesign": "Redesign this space while preserving its camera perspective",
         "remove": "Remove the specified objects and reconstruct the surrounding surfaces"}


def clean_image(file):
    with warnings.catch_warnings():
        warnings.simplefilter("error", Image.DecompressionBombWarning)
        with Image.open(file) as image:
            if image.format not in {"JPEG", "PNG", "WEBP"} or image.width * image.height > 16_000_000:
                raise ValueError()
            image.thumbnail((1600, 1600))
            output = io.BytesIO()
            ImageOps.exif_transpose(image).convert("RGB").save(output, format="JPEG", quality=90)
            return output.getvalue()


@pictures.post("/api/generate/image")
@pictures.post("/api/studio/image")
def image_request():
    if request.headers.get("X-Studio-Request") != "image":
        return jsonify(error="Submit the form from the design studio."), 403
    if not request.content_length or request.content_length > 8 * 1024 * 1024:
        return jsonify(error="Choose an image smaller than 8 MB."), 413
    mode = request.form.get("mode")
    prompt = request.form.get("prompt", "").strip()
    if mode not in MODES or not 1 <= len(prompt) <= 1000:
        return jsonify(error="Choose a tool and describe your change in up to 1,000 characters."), 400
    key = os.environ.get("POLLINATIONS_API_KEY")
    if not key:
        return jsonify(error="Image processing is unavailable until a free-tier server key is configured."), 503
    photo = None
    if mode != "generate":
        try:
            photo = clean_image(request.files["image"].stream)
        except (KeyError, OSError, ValueError, Image.DecompressionBombError, Image.DecompressionBombWarning):
            return jsonify(error="Choose a valid JPEG, PNG or WebP photo under 16 megapixels."), 400
    endpoint = "/v1/images/edits" if photo else "/v1/images/generations"
    model = "black-forest-labs/flux.2-klein-4b" if photo else "black-forest-labs/flux.1-schnell"
    headers = {"Authorization": "Bearer " + key}
    try:
        info = requests.get(BASE + "/account/key", headers=headers, timeout=12, allow_redirects=False)
        info.raise_for_status()
        permissions = info.json()
        if permissions.get("valid") is not True or permissions.get("questPollenOnly") is not True:
            return jsonify(error="Image processing requires a Pollinations key restricted to the free Quest balance."), 503
        catalog = requests.get(BASE + "/image/models", timeout=12)
        catalog.raise_for_status()
        if not any(m.get("name") == model and m.get("paid_only") is False and endpoint in m.get("supported_endpoints", [])
                   for m in catalog.json()):
            return jsonify(error="The free model for this operation is currently unavailable."), 503
        fields = {"model": model, "prompt": MODES[mode] + ". " + prompt, "response_format": "b64_json"}
        payload = {"data": fields, "files": {"image": ("reference.jpg", photo, "image/jpeg")}} if photo else {"json": fields}
        response = requests.post(BASE + endpoint, headers=headers, timeout=(8, 90), allow_redirects=False, **payload)
        if response.status_code in (402, 429):
            return jsonify(error="Free image capacity is exhausted. Try again later."), 429
        response.raise_for_status()
        data = base64.b64decode(response.json()["data"][0]["b64_json"], validate=True)
        result = clean_image(io.BytesIO(data))
        return Response(result, mimetype="image/jpeg", headers={"Cache-Control": "no-store"})
    except (requests.RequestException, OSError, KeyError, IndexError, ValueError, TypeError,
            Image.DecompressionBombError, Image.DecompressionBombWarning):
        return jsonify(error="Pollinations could not return an image. Try again later."), 502
