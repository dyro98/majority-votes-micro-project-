# Function to count how many times a candidate appears in a section
def count_votes(votes, low, high, candidate):
    count = 0
    for i in range(low, high + 1):
        if votes[i] == candidate:
            count = count + 1
    return count

