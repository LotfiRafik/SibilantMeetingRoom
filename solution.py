def minimumrooms(meetings):
    """
    Optimal solution: sort meetings by start and end time, then use two pointers to count conflicts
    Time complexity: O(n log n)
    Space complexity: O(n)
    """

    sorted_meetings_start = sorted(meetings, key=lambda x: x[0])
    sorted_meetings_end = sorted(meetings, key=lambda x: x[1])
    end_idx = nbconflicts = maxconflicts = 0

    # Iterate over all meetings
    for current_meet in sorted_meetings_start:
        nbconflicts += 1
        
        # remove all meetings that ended before the current one starts
        while(end_idx < len(sorted_meetings_end) and sorted_meetings_end[end_idx][1] <= current_meet[0]):
            nbconflicts -= 1
            end_idx += 1
        
        maxconflicts = max(maxconflicts, nbconflicts)

    return maxconflicts


testcases = [
    ([( 9,  10), ( 9.5,  11),( 10,  11.5),( 11,  12)], 2),

    ([( 8,  9), ( 9,  10),( 10,  11)], 1),

    ([( 8,  12), ( 8,  12),( 8,  12)], 3),

    ([], 0),

    ([(8, 10)], 1),
]


for testcase in testcases:
    assert minimumrooms(testcase[0]) == testcase[1]