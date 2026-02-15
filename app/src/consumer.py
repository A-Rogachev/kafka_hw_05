import logging
import os

from confluent_kafka import Consumer

logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


if __name__ == "__main__":
    config = {
        "bootstrap.servers": "kafka1:19093",
        "group.id": "consumer-ssl-group",
        "auto.offset.reset": "earliest",
        "security.protocol": "SASL_SSL",
        "sasl.mechanism": "PLAIN",
        "sasl.username": "kafkaConsumer",
        "sasl.password": os.getenv("CONSUMER_PASSWORD"),
        "ssl.endpoint.identification.algorithm": "none",
        "ssl.ca.location": "./certs_center/ca.crt",
    }
    consumer = Consumer(config)
    consumer.subscribe([os.getenv("CONSUMER_TOPIC")])
    try:
        while True:
            message = consumer.poll(1.0)
            if message is None:
                continue
            if message.error():
                logger.error("Error while getting message: %s" % message.error())
                continue
            key = message.key().decode("utf-8") if message.key() else None
            value = message.value().decode("utf-8") if message.value() else None
            logger.info(f"Got message: {key=}, {value=}, offset={message.offset()}")
    except KeyboardInterrupt:
        pass
    finally:
        consumer.close()
