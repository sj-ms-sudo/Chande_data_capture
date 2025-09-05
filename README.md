# Change Data Capture (CDC) Sync System

A Python-based system that demonstrates real-time database synchronization from multiple edge devices to a central server using Apache Kafka and SQLite. It implements a robust Change Data Capture (CDC) pattern.

## 🧠 How It Works

1.  **Edge Node:** An SQLite database with triggers automatically logs all changes (INSERT, UPDATE, DELETE) made to the `users` table into a `change_log` table.
2.  **Producer:** Continuously polls the local `change_log` table and streams any new changes to a Kafka topic.
3.  **Kafka:** Acts as a durable and scalable message bus, decoupling the edge nodes from the central server.
4.  **Consumer:** Subscribes to the Kafka topic, consumes change messages, and applies them to a central "server" database, maintaining a complete audit trail.

## 📁 Project Structure
