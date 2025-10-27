Sample Job Data
The algorithm solves for the following job set, assuming each job takes 1 unit of time:

Job ID   Deadline (Time Slot)  Profit ($)
J1          2                    60
J2          1                    100
J3          3                    20
J4          4                    40
J5          1                    20

1.JOBS List: The primary input data structure holding job details.

2.sorted() Function: The core greedy step, sorting by profit in reverse order.

3.time_slots List: Represents the schedule, where the algorithm tries to fit jobs backward from their deadlines to ensure viability.

Greedy Choice: Sort all jobs in descending order of profit.
Optimal Placement: Iterate through the sorted jobs and schedule each job into the latest available time slot before its deadline. Scheduling jobs as late as possible preserves earlier slots for even higher-profit jobs that might have tight deadlines.
The project clearly defines the job set and prints the sequential scheduling decisions.
