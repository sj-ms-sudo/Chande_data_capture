import sqlite3
import json
import time
from confluent_kafka import Producer


conf = {'bootstrap.servers': 'localhost:9092'}
producer = Producer(conf)

def delivery_report(err, msg):
    if err is not None:
        print('Message delivery failed:', err)
    else:
        print(f'Message delivered to {msg.topic()} [{msg.partition()}]')

def send_change_logs():
    conn = sqlite3.connect('local.db')
    c = conn.cursor()

    # Track the last ID we sent
    last_id = 0

    while True:
        c.execute("SELECT * FROM change_log WHERE id > ? ORDER BY id ASC", (last_id,))
        rows = c.fetchall()

        for row in rows:
            log = {
                "id": row[0],
                "table_name": row[1],
                "row_id": row[2],
                "operation": row[3],
                "time": row[4],
                "old_value": row[5],
                "new_value": row[6]
            }
            msg = json.dumps(log)
            producer.produce("change_logs", msg.encode("utf-8"), callback=delivery_report)

            # Update last_id to avoid resending
            last_id = row[0]

        producer.flush()

        # Wait before checking for new rows
        time.sleep(2)

if __name__ == "__main__":
    try:
        send_change_logs()
    except KeyboardInterrupt:
        print("Producer stopped.")

