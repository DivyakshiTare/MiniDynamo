
from hash_ring import HashRing

# Create hash ring
ring = HashRing(virtual_nodes=10)

# Add initial physical nodes
ring.add_node("Node A")
ring.add_node("Node B")
ring.add_node("Node C")

# Create 22 user keys
keys = [f"user_{i}" for i in range(1, 23)]


# Function 1: Print individual key assignments
def print_assignments(ring, keys):

    for key in keys:
        print(key, "->", ring.get_node(key))


# Function 2: Calculate distribution of keys
def get_distribution(ring, keys):

    distribution = {}

    for key in keys:

        node = ring.get_node(key)

        distribution[node] = distribution.get(node, 0) + 1

    return distribution


# --------------------------------
# INITIAL STATE
# --------------------------------

print("=" * 40)
print("INITIAL KEY ASSIGNMENTS")
print("=" * 40)

print_assignments(ring, keys)

before = get_distribution(ring, keys)

print("\nInitial distribution:")
print(before)


# --------------------------------
# ADD NODE D
# --------------------------------

print("\n" + "=" * 40)
print("ADDING NODE D")
print("=" * 40)

ring.add_node("Node D")

print("\nKey assignments after adding Node D:")

print_assignments(ring, keys)

after = get_distribution(ring, keys)

print("\nDistribution after adding Node D:")
print(after)


# --------------------------------
# REMOVE NODE A
# --------------------------------

print("\n" + "=" * 40)
print("REMOVING NODE A")
print("=" * 40)

ring.remove_node("Node A")

print("\nKey assignments after removing Node A:")

print_assignments(ring, keys)

final = get_distribution(ring, keys)

print("\nDistribution after removing Node A:")
print(final)
