import datetime as dt
import logging
import os
import time
import uuid
from typing import Final

from confluent_kafka import Producer

logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)

TOPIC_1_NAME: Final[str] = "topic-1"
TOPIC_2_NAME: Final[str] = "topic-2"
PAUSE_BETWEEN_MESSAGES: Final[float] = 0.2

YELLOW_COLOR = "\033[93m"
RESET_COLOR = "\033[0m"


if __name__ == "__main__":

    def generate_key_value() -> tuple[str, str]:
        key = f"key-{uuid.uuid4()}"
        value = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")
        return key, value

    def log_message_sent(key: str, value: str, topic: str, color=True) -> None:
        to_color = YELLOW_COLOR if color else ""
        logger.info(
            "%sMessage sent: {key=%s}, {value=%s} (topic = %s)%s"
            % (to_color, key, value, topic, RESET_COLOR)
        )

    config = {
        "bootstrap.servers": "kafka1:19093",
        "security.protocol": "SASL_SSL",
        "ssl.ca.location": "./certs_center/ca.crt",
        "ssl.certificate.location": "./certs/kafka1/kafka-1.crt",
        "ssl.key.location": "./certs/kafka1/kafka-1.key",
        "ssl.endpoint.identification.algorithm": "none",
        "sasl.mechanism": "PLAIN",
        "sasl.username": "kafkaProducer",
        "sasl.password": os.getenv("PRODUCER_PASSWORD"),
    }

    producer = Producer(config)
    try:
        while True:
            key, value = generate_key_value()
            producer.produce(TOPIC_1_NAME, key=key, value=value)
            log_message_sent(key, value, TOPIC_1_NAME, color=False)
            key, value = generate_key_value()
            producer.produce(TOPIC_2_NAME, key=key, value=value)
            log_message_sent(key, value, TOPIC_2_NAME)
            time.sleep(PAUSE_BETWEEN_MESSAGES)
    except KeyboardInterrupt:
        logger.info("Producer stopped by user")
    finally:
        producer.flush(10)
