"""
Flask application for image blur processing service.
Provides REST API for submitting images, checking status, and managing subscriptions.
"""

from flask import Flask, request, jsonify
from celery import group
from celery.result import GroupResult
import redis
import os
from tasks import blur_image_task, app as celery_app
from config import REDIS_URL


app = Flask(__name__)
cache = redis.Redis.from_url(REDIS_URL, decode_responses=True)


@app.route("/blur", methods=["POST"])
def blur():
    order_id = request.form.get("order_id")
    receiver = request.form.get("receiver")
    files = request.files.getlist("images")

    if not all([order_id, receiver, files]):
        return jsonify(error="Need 'order_id', 'receiver', 'images'"), 400

    os.makedirs("images", exist_ok=True)
    saved_paths = []
    for f in files:
        if f.filename:
            path = f"images/{f.filename}"
            f.save(path)
            saved_paths.append(path)

    task_group = group(blur_image_task.s(order_id, receiver, img) for img in saved_paths)
    task_result = task_group.apply_async()
    task_result.save()
    return jsonify(group_id=task_result.id), 202


@app.route("/status/<group_id>")
def status(group_id):
    group_task = GroupResult.restore(group_id, app=celery_app)
    if not group_task:
        return jsonify(error="Group not found"), 404

    total = len(group_task.results)
    done = group_task.completed_count()

    if group_task.ready():
        filenames = group_task.get()
        return jsonify(status="done", files=filenames)
    else:
        return jsonify(status="in progress", done=done, total=total)


@app.route("/subscribe", methods=["POST"])
def subscribe():
    data = request.get_json() or {}
    email = data.get("email")
    if not email:
        return jsonify(error="'email' required"), 400
    added = cache.sadd("subscribers", email)
    return jsonify(email=email, subscribed=bool(added)), 200


@app.route("/unsubscribe", methods=["POST"])
def unsubscribe():
    data = request.get_json() or {}
    email = data.get("email")
    if not email:
        return jsonify(error="'email' required"), 400
    removed = cache.srem("subscribers", email)
    return jsonify(email=email, unsubscribed=bool(removed)), 200

@app.route("/health")
def health():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    app.run(debug=True)
