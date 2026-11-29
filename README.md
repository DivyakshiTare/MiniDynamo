# MiniDynamo

A Dynamo-style distributed key-value store built from scratch using Python.

MiniDynamo is a learning project inspired by Amazon Dynamo's distributed database architecture. The goal is to understand and implement core distributed systems concepts, including consistent hashing, data partitioning, replication, fault tolerance, and eventual consistency.

## 🚀 Project Goals

Build a simplified distributed database that demonstrates how large-scale distributed storage systems work internally.

## 🛠️ Tech Stack

- **Language:** Python
- **Hashing Algorithm:** SHA-256
- **Version Control:** Git and GitHub

## 📂 Project Structure

```text
MiniDynamo/
│
├── hash_ring.py       # Consistent hashing implementation
├── main.py            # Main program and experiments
├── README.md          # Project documentation
└── .gitignore         # Git ignored files
```

## 🧠 Concepts Implemented

### 1. Consistent Hashing

Implemented a hash ring to distribute keys across multiple physical nodes.

- Uses SHA-256 to generate hash values.
- Maps data keys to physical nodes.
- Uses clockwise traversal to identify the responsible node.
- Maintains sorted hash positions using Python's `bisect` module.

### 2. Virtual Nodes

Each physical node is represented by multiple virtual nodes on the hash ring.

Benefits:
- Improves key distribution.
- Helps balance workloads.
- Makes node addition and removal more manageable.

### 3. Node Management

Implemented operations to:

- Add physical nodes to the hash ring.
- Remove physical nodes and their virtual nodes.
- Dynamically determine which node owns a particular key.

### 4. Key Distribution Experiments

Tested how keys are distributed across nodes.

Experiments include:
- Initial distribution across three nodes.
- Adding a fourth node.
- Removing an existing node.
- Comparing key ownership before and after topology changes.

## ⚙️ How to Run

### Prerequisites

- Python 3.8 or higher
- Git

### Clone the repository

```bash
git clone https://github.com/DivyakshiTare/MiniDynamo.git
```

### Navigate to the project

```bash
cd MiniDynamo
```

### Run the application

```bash
python main.py
```

## 📊 Example

The project initially creates three physical nodes:

```python
ring.add_node("Node A")
ring.add_node("Node B")
ring.add_node("Node C")
```

It then distributes user keys across these nodes.

Add a new node:

```python
ring.add_node("Node D")
```

Remove an existing node:

```python
ring.remove_node("Node A")
```

The hash ring dynamically determines the responsible node for each key.

## 🗺️ Development Roadmap

- [x] Implement SHA-256 hashing.
- [x] Implement consistent hashing.
- [x] Implement virtual nodes.
- [x] Implement node addition.
- [x] Implement node removal.
- [x] Experiment with key distribution.
- [ ] Implement key-value storage.
- [ ] Implement data partitioning.
- [ ] Implement data replication.
- [ ] Implement quorum-based consistency.
- [ ] Handle node failures and recovery.
- [ ] Implement inter-node communication.
- [ ] Build a distributed database interface.

## 🎯 Learning Objectives

Through MiniDynamo, I aim to understand:

- How distributed databases partition data.
- How consistent hashing minimizes data redistribution.
- How replication improves availability.
- How distributed systems handle node failures.
- How eventual consistency works.
- How distributed databases communicate across nodes.

## 📚 Inspiration

Inspired by the Amazon Dynamo paper:

*Dynamo: Amazon's Highly Available Key-value Store (2007).*

## 👩‍💻 Author

**Divyakshi Tare**

GitHub: [@DivyakshiTare](https://github.com/DivyakshiTare)

---

*MiniDynamo is an educational project built to explore distributed systems concepts through hands-on implementation.*