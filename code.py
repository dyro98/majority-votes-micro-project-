# Function to count how many times a candidate appears in a section
def count_votes(votes, low, high, candidate):
    count = 0
    for i in range(low, high + 1):
        if votes[i] == candidate:
            count = count + 1
    return count
# Divide and Conquer function to find the majority candidate
def find_majority(votes, low, high):
    # Base case: If there is only 1 vote, return that candidate
    if low == high:
        return votes[low]
    # 1. DIVIDE: Find the middle index and split into two halves
    mid = (low + high) // 2
    left_cand = find_majority(votes, low, mid)
    right_cand = find_majority(votes, mid + 1, high)
    # If both halves give the same candidate, return it
    if left_cand == right_cand:
        return left_cand
    # 2. CONQUER: Count both candidates in the current section
    total_elements = high - low + 1
    left_count = count_votes(votes, low, high, left_cand)
    right_count = count_votes(votes, low, high, right_cand)
    # Check if either candidate got more than half the votes
    if left_count > total_elements // 2:
        return left_cand
    if right_count > total_elements // 2:
        return right_cand

    # Return None if no majority in this section
    return None
# --- Main Program ---
n = int(input("Enter number of votes: "))
votes = input("Enter the votes separated by space (e.g., A B A A C A A): ").split()

if any(v.strip() == "" for v in votes):
    print("Invalid input: Candidate identifiers cannot be blank.")
    exit()
result = find_majority(votes, 0, n - 1)

if result != None:
    print("majority candidate =", result)
else:
    print("no majority")
