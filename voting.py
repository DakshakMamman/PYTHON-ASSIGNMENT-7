'''
Voting System

Task:
- Implement a simple voting system.
- Store candidates in a dictionary { 'candidate_name': vote_count }
- Allow voters (by ID) to vote only once.
- Use *args to register multiple candidates at once.
- Use **kwargs to update candidate details like party, region.


// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Candidate as a class.
- Voter as a class with has_voted flag.
- Election as a manager class.
'''


candidates = {}
voters = set()
candidate_metadata = {}

def register_candidates(*args, **kwargs):
    for candidate in args:
        if candidate not in candidates:
            candidates[candidate] = 0  
            candidate_metadata[candidate] = kwargs.copy() 

def cast_vote(voter_id, candidate):
    if voter_id in voters:
        return f"Voter {voter_id} has already voted."
    
    if candidate not in candidates:
        return f"Candidate '{candidate}' not found."

    candidates[candidate] += 1
    voters.add(voter_id)
    return f"Vote casted for {candidate}."

def election_result():
    if not candidates:
        return {
            "winners": [],
            "candidates": candidates
        }
    
    max_votes = max(candidates.values())
    winners = [] 
        for name, votes in candidates.items()
            if votes == max_votes
                return {
                    "winners": winners,
                    "candidates": candidates,
                    "metadata": candidate_metadata
                }
register_candidates("Tom", "Mimi", party="PDP", region="South")
register_candidates("Charlie", party="APC", region="North")

print(cast_vote("voter1", "Tom"))   
print(cast_vote("voter2", "Mimi"))     
print(cast_vote("voter1", "Mimi"))     

print(election_result())
