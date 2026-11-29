# MiniDynamo – Learning Notes

## 1. Introduction to Distributed Systems

### What is a Distributed System?

A distributed system is a collection of independent computers (called nodes) that communicate with each other over a network and work together as a single system.

Instead of storing and processing everything on one machine, the workload is distributed across multiple machines.

**Example:**

Imagine an application with millions of users. A single server might struggle to handle all requests. We can distribute the workload across multiple servers:

- Node A handles some users.
- Node B handles other users.
- Node C handles the remaining users.

Together, these nodes serve the application.

### Why Do We Need Distributed Systems?

1. **Scalability:** Add more machines as the number of users and requests increases.
2. **Availability:** The system can continue operating even if some machines fail.
3. **Fault Tolerance:** Failures in one node should not necessarily bring down the entire system.
4. **Performance:** Workloads can be distributed across multiple machines.
5. **Large-Scale Storage:** Data can be distributed across machines instead of being restricted to one server.

### Real-World Examples

- Amazon DynamoDB
- Apache Cassandra
- Google Bigtable
- Redis Cluster
- MongoDB Sharded Clusters

---

## 2. Data Partitioning (Sharding)

### What is Data Partitioning?

Data partitioning is the process of dividing a large dataset into smaller parts and distributing those parts across multiple machines.

Each machine stores or manages only a portion of the overall data.

**Example:**

Suppose an application has these users:

User 1, User 2, User 3, User 4, User 5, User 6.

We distribute them across three nodes:

- Node A: User 1, User 2
- Node B: User 3, User 4
- Node C: User 5, User 6

This division is called partitioning or sharding.

### Why Is Partitioning Important?

- Reduces the amount of data handled by each machine.
- Allows horizontal scaling.
- Distributes requests across multiple nodes.
- Helps systems handle growing datasets.

### Horizontal vs Vertical Scaling

**Horizontal Scaling**

Adding more machines to distribute the workload.

Example: Increasing the cluster from three nodes to six nodes.

**Vertical Scaling**

Increasing the resources of an existing machine.

Example: Increasing a server's RAM or CPU capacity.

---

## 3. Traditional Hashing

### What Is Hashing?

Hashing is the process of converting an input, such as a user ID or key, into a numerical value using a hash function.

A hash function produces a hash value that can be used to determine where data should be stored.

### Traditional Modulo Hashing

A common partitioning technique is:

**Hash value modulo number of nodes**

For example, suppose there are three nodes.

A key is assigned to a node based on its hash value and the number of available nodes.

The result determines which node owns that key.

### Problem with Traditional Hashing

Suppose we have three nodes:

- Node A
- Node B
- Node C

Now we add Node D.

The total number of nodes changes from three to four.

Since the number of nodes is part of the modulo calculation, many keys can receive different assignments.

This causes a large amount of data redistribution.

### Disadvantages

- Adding a node can change the ownership of many keys.
- Removing a node can also change many assignments.
- Large-scale data movement can be expensive.
- It becomes difficult to scale distributed systems efficiently.

This problem motivates the use of **Consistent Hashing**.

---

## 4. Consistent Hashing

### What Is Consistent Hashing?

Consistent hashing is a data-distribution technique that minimizes the number of keys that need to be reassigned when nodes are added or removed.

It is particularly useful in distributed systems where machines frequently join or leave a cluster.

### How Does It Work?

Consistent hashing represents the hash space as a circular structure called a **hash ring**.

Both nodes and data keys are mapped onto this ring using a hash function.

Each key is assigned to the first available node encountered while moving clockwise around the ring.

### Understanding the Hash Ring

Imagine a circular ring containing positions from 0 to 99.

Suppose the physical nodes are placed at these positions:

- Node A: 15
- Node B: 45
- Node C: 75

A key is also assigned a position on the ring.

For example:

- Key 1: Position 20
- Key 2: Position 50
- Key 3: Position 90

The ownership becomes:

- Key 1 belongs to Node B.
- Key 2 belongs to Node C.
- Key 3 belongs to Node A.

Why?

Because each key moves clockwise until it encounters the next node.

### Wraparound Property

The hash ring is circular.

If a key is placed after the final node, it wraps around to the beginning of the ring.

For example, if a key is at position 90 and the next node is at position 15, the key belongs to that node.

This is called wraparound.

### Main Advantage

When a node is added or removed, only keys belonging to the affected ranges generally need to be reassigned.

This minimizes unnecessary data movement.

---

## 5. SHA-256 Hashing

### What Is SHA-256?

SHA-256 is a cryptographic hash function from the SHA-2 family.

It converts an input of arbitrary length into a fixed-length hash value of 256 bits.

### Important Properties

1. **Deterministic:** The same input always produces the same hash.
2. **Fixed Length:** The output is always 256 bits.
3. **Large Hash Space:** It provides a very large range of possible hash values.
4. **Avalanche Effect:** A small change in input produces a significantly different hash output.
5. **One-Way Function:** Recovering the original input from its hash is computationally impractical.

### Why Use SHA-256 in MiniDynamo?

We need a consistent way to convert both node identifiers and data keys into positions on the hash ring.

SHA-256 provides:

- Deterministic placement.
- A large hash space.
- Good distribution properties for typical inputs.

An important distinction: MiniDynamo uses SHA-256 primarily for stable hash placement and distribution, not because it needs cryptographic protection.

---

## 6. Hash Ring Architecture

The hash ring is the central structure used by consistent hashing.

It contains:

- Hash positions.
- Node ownership information.
- An ordered arrangement of positions.
- A circular relationship between the final and first positions.

### Physical Nodes

A physical node represents an actual machine or server in the distributed system.

For example:

- Node A
- Node B
- Node C

### Virtual Nodes

A virtual node is a logical position on the hash ring that represents a physical node.

Instead of placing each physical node at only one position, we place multiple virtual positions for each physical node.

For example:

- Node A may have 10 virtual nodes.
- Node B may have 10 virtual nodes.
- Node C may have 10 virtual nodes.

All virtual nodes belonging to Node A still represent the same physical machine.

### Why Do We Need Virtual Nodes?

If each physical node has only one position, the distribution of keys may be uneven.

One node might receive significantly more keys than another.

Virtual nodes help distribute ownership more evenly around the ring.

### Advantages of Virtual Nodes

1. Better key distribution.
2. Reduced chances of uneven partitioning.
3. Easier balancing when nodes are added or removed.
4. Support for machines with different capacities by assigning them different numbers of virtual nodes.

### Disadvantages

1. More virtual nodes require more metadata.
2. Ring management becomes more complex.
3. More virtual positions can increase lookup and maintenance overhead.

---

## 7. Adding a Node in Consistent Hashing

Suppose the existing cluster contains:

- Node A
- Node B
- Node C

Now we add Node D.

The new node receives positions on the hash ring.

Only keys belonging to the ranges taken over by Node D need to be reassigned.

Other keys generally continue to belong to their previous nodes.

### Why Is This Better?

In traditional modulo hashing, adding a node can change the assignment of many keys.

In consistent hashing, only a limited portion of keys generally moves.

### Important Point

Adding a node does not guarantee that every node will have exactly the same number of keys.

The result depends on the positions of the nodes, virtual nodes, and keys on the ring.

---

## 8. Removing a Node in Consistent Hashing

Suppose the cluster contains:

- Node A
- Node B
- Node C

Now Node A is removed.

Its virtual positions are removed from the hash ring.

Keys previously assigned to those positions are reassigned to the next available nodes in the clockwise direction.

Keys belonging to unaffected ranges generally remain where they were.

### Why Is This Useful?

A distributed system must handle machines that become unavailable or need maintenance.

Consistent hashing helps reduce the number of keys that need reassignment when a node leaves the cluster.

---

## 9. Load Balancing and Key Distribution

### What Is Load Balancing?

Load balancing is the process of distributing work across multiple machines so that no single machine becomes unnecessarily overloaded.

In MiniDynamo, we examine how many keys are assigned to each node.

For example:

| Node | Number of Keys |
|---|---:|
| Node A | 350 |
| Node B | 330 |
| Node C | 320 |

This is a relatively balanced key distribution.

### Why Is Key Distribution Important?

If one node receives too many keys, it may experience:

- Higher memory usage.
- More storage requirements.
- Increased request traffic.
- Higher CPU utilization.

### Does Equal Key Distribution Mean Equal Workload?

No.

Two nodes may own the same number of keys but handle very different amounts of traffic.

For example:

- Node A owns 100 keys, each receiving 10 requests per second.
- Node B owns 100 keys, each receiving 1,000 requests per second.

Both nodes own the same number of keys, but Node B handles much more traffic.

Therefore, key distribution is only one measure of balance.

### Why Test With More Keys?

A small sample of keys may produce an uneven or misleading distribution.

Testing with hundreds or thousands of keys gives a better understanding of how the ring distributes ownership.

---

## 10. Consistent Hashing vs Traditional Hashing

| Feature | Traditional Modulo Hashing | Consistent Hashing |
|---|---|---|
| Basic approach | Hash modulo node count | Hash ring |
| Node addition | Can remap many keys | Usually moves a limited range of keys |
| Node removal | Can remap many keys | Usually moves keys from affected ranges |
| Data movement | Potentially high | Generally lower |
| Scalability | Less convenient for changing clusters | Better suited to dynamic clusters |
| Complexity | Simple | More complex |
| Virtual nodes | Not inherent | Commonly used |

---

## 11. Advantages of Consistent Hashing

1. Minimizes key reassignment during node changes.
2. Supports horizontal scaling.
3. Reduces unnecessary data movement.
4. Works well in dynamic distributed environments.
5. Virtual nodes help improve distribution.
6. Supports adding and removing machines without completely reorganizing the cluster.

## 12. Disadvantages of Consistent Hashing

1. More complex than traditional hashing.
2. Distribution may still be uneven.
3. Virtual nodes increase metadata and management overhead.
4. It does not automatically migrate actual data.
5. It does not provide replication or fault tolerance by itself.
6. Additional mechanisms are required for failure detection and recovery.

---

## 13. Real-World Applications

Consistent hashing is used in distributed infrastructure where data or requests need to be assigned to machines.

Examples include:

- **Amazon Dynamo:** Distributed key-value storage architecture.
- **Apache Cassandra:** Uses partitioning techniques based on token ranges.
- **Distributed Caching:** Helps distribute cache keys across multiple servers.
- **Redis Cluster:** Uses hash slots to distribute keys across cluster nodes.
- **Load Distribution:** Helps route requests to particular servers.

Different systems may implement partitioning differently, but the underlying goal is similar: distribute data or work while reducing disruption when the cluster changes.

---

## 14. Interview Questions and Answers

### Q1. What is a distributed system?

A distributed system consists of multiple independent computers that communicate and coordinate to provide a common service.

### Q2. What is sharding?

Sharding is the process of dividing a dataset into smaller partitions and distributing them across multiple machines.

### Q3. What is the problem with traditional modulo hashing?

When the number of nodes changes, many keys may receive different assignments, resulting in significant data redistribution.

### Q4. What is consistent hashing?

Consistent hashing is a technique that distributes keys across nodes using a hash ring and minimizes key reassignment when nodes join or leave.

### Q5. What is a hash ring?

A hash ring is a circular representation of the hash space where both keys and nodes are assigned positions.

### Q6. How is a key assigned to a node?

The key is hashed to a position on the ring. Moving clockwise from that position, the first available node owns the key.

### Q7. What is wraparound?

Wraparound means that when a search reaches the end of the circular hash ring, it continues from the beginning.

### Q8. Why are virtual nodes used?

Virtual nodes create multiple logical positions for each physical node, improving the distribution of keys and reducing imbalance.

### Q9. What happens when a node is added?

The new node receives positions on the ring. Keys belonging to the affected ranges may be reassigned to it.

### Q10. What happens when a node is removed?

Its virtual positions are removed, and keys previously assigned to those positions move to the next available nodes.

### Q11. Does consistent hashing guarantee perfectly equal distribution?

No. It reduces imbalance, but perfect equality is not guaranteed.

### Q12. Does consistent hashing automatically migrate data?

No. It determines the new ownership of keys. Actual data migration requires additional mechanisms.

### Q13. Is consistent hashing the same as replication?

No. Consistent hashing determines where data belongs. Replication maintains multiple copies of data.

### Q14. Why is consistent hashing useful in distributed databases?

It reduces unnecessary data movement when the cluster changes, making scaling and node replacement more efficient.

### Q15. Does equal key distribution guarantee equal workload?

No. Different keys may receive different numbers of requests and consume different amounts of resources.

---

## 15. Key Takeaways

- Distributed systems use multiple machines to provide scalable services.
- Sharding divides data across multiple machines.
- Traditional modulo hashing can cause significant reassignment when the number of nodes changes.
- Consistent hashing uses a circular hash ring to minimize reassignment.
- SHA-256 provides deterministic hash values and a large hash space.
- Virtual nodes improve key distribution.
- Adding or removing a node generally affects only a portion of the keys.
- Consistent hashing determines ownership but does not automatically move or replicate data.
- Load balancing requires more than simply counting keys.
