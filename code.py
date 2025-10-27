import time

# --- 1. Job Data Structure ---
# Each job is a dictionary: {'id': str, 'deadline': int, 'profit': int}

JOBS = [
    {'id': 'J1', 'deadline': 2, 'profit': 60},
    {'id': 'J2', 'deadline': 1, 'profit': 100},
    {'id': 'J3', 'deadline': 3, 'profit': 20},
    {'id': 'J4', 'deadline': 2, 'profit': 40},
    {'id': 'J5', 'deadline': 1, 'profit': 20}
]

# Assuming each job takes exactly 1 unit of time.

# ====================================================
# 2. Greedy Job Scheduling Algorithm
# ====================================================

def greedy_job_scheduler(jobs):
    """
    Solves the Job Scheduling Problem using a Greedy approach.
    Strategy: Select jobs with the highest profit first.
    """
    
    # 1. Sort the jobs in descending order of profit (The Greedy Choice)
    # This is the single, crucial greedy decision.
    sorted_jobs = sorted(jobs, key=lambda x: x['profit'], reverse=True)
    
    start_time = time.time()
    
    # Find the maximum deadline to determine the total time slots needed.
    max_deadline = max(job['deadline'] for job in jobs)
    
    # Initialize time slots. The index represents the time slot (0, 1, 2, ...).
    # Value is the ID of the job scheduled in that slot, initialized to None.
    time_slots = [None] * max_deadline
    
    scheduled_jobs = []
    total_profit = 0
    
    print(f"Total time slots available (Max Deadline): {max_deadline}")
    print("-" * 40)
    
    # 2. Iterate through the sorted jobs and schedule them greedily
    for job in sorted_jobs:
        job_id = job['id']
        deadline = job['deadline']
        profit = job['profit']
        
        # Check time slots backward from the job's deadline to time slot 1 (index 0).
        # This is because we want to schedule the job as late as possible 
        # to keep earlier slots open for other, higher-priority jobs.
        
        # Loop from deadline - 1 down to 0
        for i in range(deadline - 1, -1, -1):
            
            if time_slots[i] is None:
                # Slot is free! Schedule the job here.
                time_slots[i] = job_id
                scheduled_jobs.append(job)
                total_profit += profit
                print(f"Scheduled {job_id} (Profit: {profit}) in Slot {i+1} (Deadline: {deadline}).")
                
                # Found a slot, move to the next job (Break the inner loop)
                break
            
            # If the loop finishes without a break, the job couldn't be scheduled.

    end_time = time.time()
    
    return scheduled_jobs, total_profit, time_slots, end_time - start_time

# ====================================================
# 3. Execution and Analysis
# ====================================================

if __name__ == "__main__":
    
    # Execute the solver
    results, profit, schedule, run_time = greedy_job_scheduler(JOBS)
    
    # Print Final Results
    print("-" * 40)
    print("--- 💰 Final Results ---")
    print(f"Optimal Job Sequence (Time Slots 1 to {len(schedule)}): {schedule}")
    print(f"Scheduled Jobs (IDs): {[job['id'] for job in results]}")
    print(f"Maximum Total Profit Achieved: ${profit}")
    print(f"Execution Time: {run_time:.6f} seconds")
    print("-" * 40)
    print("\nGreedy Strategy Summary: We prioritized J2 ($100), J1 ($60), and J4 ($40), sacrificing J3 and J5 to maximize profit.")
