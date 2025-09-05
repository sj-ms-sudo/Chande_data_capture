import sqlite3
import json
from confluent_kafka import Consumer

conf = {
    'bootstrap.servers': 'localhost:9092',
    'group.id': 'log_consumers',
    'auto.offset.reset': 'earliest'
}

consumer = Consumer(conf)

consumer.subscribe(['change_logs'])

# Setup database
conn = sqlite3.connect('server_change_log.db')
c = conn.cursor()

c.execute('''CREATE TABLE IF NOT EXISTS change_log (
    id INTEGER,
    table_name TEXT,
    row_id INTEGER,
    operation TEXT,
    time TEXT,
    old_value TEXT,
    new_value TEXT
)''')

conn.commit()

print("📥 Waiting for logs...")

try:
    while True:
        msg = consumer.poll(1.0)

        if msg is None:
            continue
        if msg.error():
            print(f"Consumer error: {msg.error()}")
            continue

        # Parse Kafka message
        log = json.loads(msg.value().decode("utf-8"))

        # Insert into server_change_log.db
        c.execute(
            "INSERT INTO change_log (id, table_name, row_id, operation, time, old_value, new_value) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (log["id"], log["table_name"], log["row_id"], log["operation"], log["time"], log["old_value"], log["new_value"])
        )
        conn.commit()

        # Print confirmation
        print(f"📥 Logged change: {log['id']} | {log['table_name']} | {log['operation']} | {log['new_value']}")

except KeyboardInterrupt:
    print("🛑 Consumer stopped.")

finally:
    consumer.close()
    conn.close()

