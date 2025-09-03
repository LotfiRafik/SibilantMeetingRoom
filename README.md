# SibilantMeetingRoom

### Brut force intuition 

For each meeting, find the maximum number of meetings that conflicts with it and occurs at same time.

### Optimized approch intuition

Iterate through meetings (ordered by start hour), and keep tracking the number meetings that occurs at same time. Whenever we add new meeting : we increment counter and substruct the number of meetings that have endeed before the newly added meeting as those meetings free the rooms they occupied.