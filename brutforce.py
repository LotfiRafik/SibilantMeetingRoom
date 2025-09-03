def conflicts(meet1, meet2):
    return meet1[1] > meet2[0] >= meet1[0] or meet2[1] > meet1[0] >= meet2[0]

def minimumrooms(meetings):
    """
    Bruteforce solution: for each meeting, count how many conflicts it has with other meetings
    Time complexity: O(n^2)
    Space complexity: O(n)
    """

    # Order meetings by start date    
    if len(meetings) < 2:
        return len(meetings)

    max_nbconflicts = 0
    for i, meet1 in enumerate(meetings):
        group = [meet1]

        # Previous meetings
        for j in range(i-1, -1, -1):
            if conflicts(meet1, meetings[j]):
                group.append(meetings[j])
                
        # update max conf
        max_nbconflicts = max(max_nbconflicts, len(group))

        # Next meetings
        for k in range(i+1, len(meetings)):
            if meetings[k][0] >= meet1[0]:
                break # all next ones will be same
            # filter group
            group = [e for e in group if e[1] > meetings[k][0]]
            group.append(meetings[k])
            # update max conf
            max_nbconflicts = max(max_nbconflicts, len(group))    

    return max_nbconflicts


testcases = [
    ([( 9,  10), ( 9.5,  11),( 10,  11.5),( 11,  12)], 2),

    ([( 8,  9), ( 9,  10),( 10,  11)], 1),

    ([( 8,  12), ( 8,  12),( 8,  12)], 3),

    ([], 0),

    ([(8, 10)], 1),
]


for testcase in testcases:
    assert minimumrooms(testcase[0]) == testcase[1]