#!/bin/bash

echo 'Waiting for Kafka brokers to be ready...'
until /usr/bin/kafka-broker-api-versions --bootstrap-server kafka1:19092 \
    --command-config /etc/kafka/admin.properties > /dev/null 2>&1; do
    echo 'Brokers not ready yet, waiting...'
    sleep 2
done

echo 'Kafka brokers are ready! Creating topics and configuring ACLs...'
echo 'Creating Kafka topics...'

for topic_name in topic-1 topic-2; do
/usr/bin/kafka-topics --bootstrap-server kafka1:19092 \
    --command-config /etc/kafka/admin.properties \
    --create --topic $topic_name \
    --partitions 3 --replication-factor 2 --if-not-exists \
    --config retention.ms=259200000 \
    --config retention.bytes=10737418240 || true;
echo "Topic $topic_name created!"
done

echo 'All topics created successfully! Configuring ACLs...'

usr_acl() { /usr/bin/kafka-acls --bootstrap-server kafka1:19092 --command-config /etc/kafka/admin.properties "$@"; }

usr_acl --add --allow-principal User:kafkaProducer --operation Write --operation Describe --topic topic-1 || true
usr_acl --add --allow-principal User:kafkaProducer --operation Write --operation Describe --topic topic-2 || true

usr_acl --add --allow-principal User:kafkaConsumer --operation Read --operation Describe --topic topic-1 || true
usr_acl --add --allow-principal User:kafkaConsumer --operation Read --operation Describe --group '*' || true

# usr_acl --add --deny-principal User:kafkaConsumer --operation Read --topic topic-2 || true

echo 'ACL configuration completed!'
usr_acl --list || true
echo 'Init process completed!'

