# Class Representative Election - Majority Vote Finder

## Problem Statement
A class conducts an election for its representative where each student casts one vote for a candidate. Given `n` votes as candidate identifiers, the program must determine whether any candidate received strictly more than half of all votes (`> n/2`). If no candidate crosses this threshold, the program reports that there is no majority.

## Selected Strategy and Justification
* **Selected Strategy:** Divide and Conquer
* **Justification:** If a candidate holds a majority (`> n/2` votes) in the entire list of votes, that candidate must also hold a majority in at least one of the two halves of the list. 
  * **Divide:** The list of votes is recursively divided into two equal halves (`left` and `right`) until single-element sublists are reached.
  * **Conquer & Combine:** Each single vote acts as a local majority. As the recursive calls return, if both halves agree on a candidate, that candidate is returned. If they disagree, the algorithm counts the occurrences of both candidates across the combined segment and returns whichever candidate exceeds half the segment's length.
  * **Efficiency:** This approach avoids comparing every vote against every other vote (O(n²) brute force) and solves the problem cleanly in **\(O(n \log n)\)** time complexity.

## Tools Used
* **Programming Language:** Python 3.x
* **Code Editor / IDE:** VS Code (or IDLE)
* **Version Control:** Git & GitHub

## Execution Steps
1. Ensure **Python 3** is installed on your system.
2. Clone or download this repository to your local machine:
   ```bash
   git clone <your-repository-url>
   cd <repository-folder-name>
   ```
3. Run the Python script from the terminal or command prompt:
   ```bash
   python majority_vote.py
   ```
4. Enter the total number of votes (`n`) when prompted, followed by the space-separated candidate names/identifiers.

## Sample Input and Output

### Test Case 1: Majority Exists
**Input:**
```text
Enter number of votes: 7
Enter the votes separated by space (e.g., A B A A C A A): A B A A C A A
```
**Output:**
```text
majority candidate = A
```

### Test Case 2: No Majority Exists
**Input:**
```text
Enter number of votes: 6
Enter the votes separated by space (e.g., A B A A C A A): A B C A B C
```
**Output:**
```text
no majority
```

## Screenshots
*(Note: Replace the placeholders below with actual screenshots of your terminal output after uploading them to a `screenshots/` folder in your repo)*

<img width="1053" height="609" alt="image" src="https://github.com/user-attachments/assets/e54db202-ad89-4a5e-a0d6-484f69a0f01b" />
<img width="623" height="208" alt="image" src="https://github.com/user-attachments/assets/3570ac4f-156c-45f9-b1af-ebf173f2ff29" />

## Conclusion
The Divide and Conquer algorithm was successfully implemented in Python to determine the majority winner in a class election. Breaking the problem into smaller subproblems simplifies verification and ensures reliable results even when no candidate achieves an absolute majority.
