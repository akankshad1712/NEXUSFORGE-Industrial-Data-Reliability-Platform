"""Outbox dispatcher orchestration.

Production repository must atomically claim rows using SKIP LOCKED, publish with
stable event keys, then mark published. A crash after publish but before marking
can duplicate delivery; consumers therefore MUST be idempotent.
"""
import asyncio
import logging

logger = logging.getLogger(__name__)

async def dispatch_forever(repository, publisher, poll_seconds: float = 1.0):
    while True:
        batch = repository.claim_batch(limit=100)
        if not batch:
            await asyncio.sleep(poll_seconds)
            continue
        for message in batch:
            try:
                await publisher.publish(message.topic, message.key, message.payload)
                repository.mark_published(message.id)
            except Exception:
                logger.exception("outbox_publish_failed", extra={"message_id": message.id})
                # Repository should persist attempts/next_attempt_at for bounded retry.
