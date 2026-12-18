"""Consumer processing boundary; persist inbox/dedup row in same transaction as effects."""

async def handle_event(event: dict, inbox_repository, processor):
    event_id = event["event_id"]
    if inbox_repository.already_processed(event_id):
        return "duplicate_ignored"
    # processor.apply() and inbox_repository.mark_processed() must share a transaction.
    processor.apply(event)
    inbox_repository.mark_processed(event_id)
    return "processed"
