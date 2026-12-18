from nexusforge.application.replay import ReplayCommand, validate_replay


def replay_dead_letter(command: ReplayCommand, authorized_tenant: str, publisher):
    validate_replay(command, authorized_tenant)
    publisher.republish(command.event_id, command.tenant_id, reason=command.reason)
