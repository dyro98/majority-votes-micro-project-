# majority-votes-micro-project-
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
