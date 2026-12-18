import json

from aiokafka import AIOKafkaProducer


class KafkaEventPublisher:
    def __init__(self, bootstrap_servers: str):
        self.bootstrap_servers = bootstrap_servers
        self.producer = None

    async def start(self):
        self.producer = AIOKafkaProducer(
            bootstrap_servers=self.bootstrap_servers,
            enable_idempotence=True,
            acks="all",
            compression_type="gzip",
        )
        await self.producer.start()

    async def publish(self, topic: str, key: str, payload: dict):
        if self.producer is None:
            raise RuntimeError("Kafka producer is not started")
        await self.producer.send_and_wait(topic, key=key.encode(), value=json.dumps(payload).encode())

    async def stop(self):
        if self.producer:
            await self.producer.stop()
            self.producer = None
