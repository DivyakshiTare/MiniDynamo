
class VectorClock:

    def __init__(self, clock=None):
        """
        Initialize a vector clock.
        Each node maintains its own update counter.
        """
        self.clock = clock.copy() if clock else {}

    def increment(self, node):
        """
        Increment the counter of the node performing the update.
        """
        if node not in self.clock:
            self.clock[node] = 0

        self.clock[node] += 1

    def get_clock(self):
        """
        Return the current vector clock.
        """
        return self.clock.copy()

    def merge(self, other_clock):
        """
        Merge another vector clock into this one.
        Take the maximum counter for every node.
        """
        all_nodes = set(self.clock.keys()) | set(other_clock.keys())

        for node in all_nodes:
            self.clock[node] = max(
                self.clock.get(node, 0),
                other_clock.get(node, 0)
            )

    @staticmethod
    def compare_vector_clocks(v1, v2):
        """
        Compare two vector clocks.

        Returns:
            -1 : v1 is older than v2
             1 : v1 is newer than v2
             0 : Both versions are identical
             2 : Versions are concurrent
        """

        nodes = set(v1.keys()) | set(v2.keys())

        v1_greater = False
        v2_greater = False

        for node in nodes:

            count1 = v1.get(node, 0)
            count2 = v2.get(node, 0)

            if count1 > count2:
                v1_greater = True

            elif count2 > count1:
                v2_greater = True

        if v1_greater and v2_greater:
            return 2

        elif v1_greater:
            return 1

        elif v2_greater:
            return -1

        else:
            return 0

# ==========================================
# TESTING VECTOR CLOCK IMPLEMENTATION
# ==========================================

if __name__ == "__main__":

    # Test 1: Basic increment
    print("TEST 1: Incrementing Vector Clock")

    clock = VectorClock({"A": 0, "B": 0})
    print("Before update:", clock.get_clock())

    clock.increment("A")

    print("After Node A update:", clock.get_clock())

    clock.increment("B")

    print("After Node B update:", clock.get_clock())

    # Test 2: Comparing older and newer versions
    print("\nTEST 2: Comparing Versions")

    v1 = {"A": 1, "B": 0}
    v2 = {"A": 2, "B": 0}

    result = VectorClock.compare_vector_clocks(v1, v2)

    print("Comparison result:", result)
    print("Expected: -1 (v1 is older)")

    # Test 3: Concurrent versions
    print("\nTEST 3: Concurrent Versions")

    v3 = {"A": 1, "B": 0}
    v4 = {"A": 0, "B": 1}

    result = VectorClock.compare_vector_clocks(v3, v4)

    print("Comparison result:", result)
    print("Expected: 2 (concurrent)")

    # Test 4: Identical versions
    print("\nTEST 4: Identical Versions")

    v5 = {"A": 2, "B": 1}
    v6 = {"A": 2, "B": 1}

    result = VectorClock.compare_vector_clocks(v5, v6)

    print("Comparison result:", result)
    print("Expected: 0 (identical)")

    # Test 5: Merging two vector clocks
    print("\nTEST 5: Merging Vector Clocks")

    clock1 = VectorClock({"A": 2, "B": 0})
    clock2 = {"A": 1, "B": 3}

    clock1.merge(clock2)

    print("Merged clock:", clock1.get_clock())
    print("Expected:", {"A": 2, "B": 3})