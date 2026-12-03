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
