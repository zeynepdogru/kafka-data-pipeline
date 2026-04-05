# Real-Time Data Pipeline (Kafka + Python + PostgreSQL)

## 🚀 Project Overview
This project demonstrates a real-time data pipeline using Apache Kafka, Python, and PostgreSQL.

## 🏗️ Architecture
Producer → Kafka → Consumer → JSON (Data Lake) → PostgreSQL (Data Warehouse)

## 🧰 Technologies
- Apache Kafka
- Python (kafka-python, psycopg2)
- PostgreSQL
- Docker

## 📂 Project Structure
```text
kafka-event-demo/
│
├── producer/
│ └── producer.py # Produces events to Kafka topic
│
├── consumer/
│ └── consumer.py # Consumes events from Kafka and writes to JSON/PostgreSQL
│
├── docker-compose.yml # Kafka, Zookeeper, PostgreSQL services
├── requirements.txt # Python dependencies
└── README.md # Project documentation
```


## ⚙️ How to Run

### 1. Start Kafka & Zookeeper
```bash
docker compose up -d
```
### 2. Create PostgreSQL Table

Connect to PostgreSQL:
```bash
docker exec -it data_eng_db psql -U postgres -d test_db
```

Then run:
```sql
CREATE TABLE events (
    id SERIAL PRIMARY KEY,
    user_id INT,
    action TEXT,
    timestamp DOUBLE PRECISION
);
```

### 3. Run Producer
```bash
python producer/producer.py
```

The producer will start sending random events to the Kafka topic.

### 4. Run Consumer
```bash
python consumer/consumer.py
```

The consumer will read events from Kafka and:
Append them to events.json (Data Lake simulation)
Insert them into PostgreSQL events table (Data Warehouse)

### 5. Example Queries in PostgreSQL
```sql
-- Select all events
SELECT * FROM events;
```

```sql
-- Count events by action
SELECT action, COUNT(*) FROM events GROUP BY action;
```

## 📌 Features
* **Real-time event streaming** with Kafka.
* **Data storage in JSON** (Data Lake simulation).
* **Data storage in PostgreSQL** (Data Warehouse).
* **Dockerized infrastructure** for easy setup.

## 💡 Notes
* Data (JSON file and PostgreSQL records) is not stored in the repository
* Make sure **Docker** and **Python 3.11+** are installed.
* Activate your virtual environment before running Python scripts:
```bash
source venv/bin/activate
pip install -r requirements.txt
```
