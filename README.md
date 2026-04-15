# 🚦 Real-Time Traffic Intelligence & Failure Detection Platform

A high-performance, distributed data platform designed to monitor urban traffic flow in real-time and detect system-level failures using **Apache Kafka**, **PySpark Structured Streaming**, and **Docker**.

## 🧠 Project Vision
Most traffic systems focus only on counting cars. This platform takes a **System Reliability** approach by combining:
1.  **Traffic Analytics**: Real-time congestion levels and speed monitoring.
2.  **Intelligence Layer**: Automated detection of "Silent Failures" such as sensor malfunctions (negative counts) and high data latency.
3.  **Scalable Architecture**: Built on a distributed backbone capable of handling high-velocity data streams.

---

## 🛠️ Technical Stack
-   **Processing**: PySpark Structured Streaming (Distributed ETL)
-   **Messaging**: Apache Kafka (Message Broker)
-   **Ingestion**: Python Data Simulator (Producer)
-   **Visualization**: Streamlit (Real-time Dashboard)
-   **Orchestration**: Docker & Docker Compose
-   **Storage**: SQLite (Integrated for lightweight real-time querying)

---

## 🏗️ System Architecture
```text
Traffic Data Simulator (Producer)
        ↓
     Kafka (Streaming Layer)
        ↓
   PySpark Processing (Consumer)
        ↓
 ┌───────────────┬────────────────┐
 │               │                │
Congestion   Anomaly Detection   Data Storage
Detection        Engine           (SQLite)
 │               │                │
 └──────→ Dashboard + Alerts ←────┘
```

---

## 🚀 How to Run (One-Command Launch)

### Prerequisites
-   Docker Desktop installed and running.

### 1. Start the Platform
Run the following command in the project root:
```powershell
docker-compose up --build
```

### 2. Access the Intelligence Dashboard
Open your browser to:
👉 **[http://localhost:8501](http://localhost:8501)**

---

## 🎯 Key Skills Demonstrated
-   **Data Engineering**: Designing end-to-end streaming pipelines (Kafka → Spark).
-   **Distributed Systems**: Utilizing PySpark for real-time data transformations.
-   **Reliability Engineering**: Implementing anomaly detection logic to ensure data integrity.
-   **DevOps**: Containerizing multi-service architectures for seamless deployment.

---

## 📂 Project Structure
-   `producer/`: Simulated traffic data generation with intentional failure injection.
-   `consumer/`: PySpark Structured Streaming engine.
-   `processing/`: Logic for traffic classification and sensor integrity checks.
-   `dashboard/`: Interactive Real-time UI.
-   `docker-compose.yml`: Multi-service orchestration configuration.
