"""Placeholder for a future Redis/Celery worker.

The MVP routes notifications synchronously after post creation. For production,
move route_post into a durable queue and use retries plus an outbox pattern.
"""
