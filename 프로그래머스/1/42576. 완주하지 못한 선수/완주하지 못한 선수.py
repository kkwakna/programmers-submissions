def solution(participant, completion):
    answer = ''
    part_dict = dict()
    comp_dict = dict()
    
    for p in participant:
        if p not in part_dict:
            part_dict[p] = 1
        else:
            part_dict[p] += 1
    for c in completion:
        if c not in comp_dict:
            comp_dict[c] = 1
        else: 
            comp_dict[c] += 1
    
    for p in part_dict:
        if p not in comp_dict or part_dict[p] > comp_dict[p]:
            answer+=p
    return answer