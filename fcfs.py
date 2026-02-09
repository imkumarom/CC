def fcfs(processes, burst_times, arrival_times=None):
    n = len(processes)
    if n == 0:
        print("No processes provided.")
        return

    if len(burst_times) != n:
        raise ValueError("`processes` and `burst_times` must have the same length")

    if arrival_times is None:
        arrival_times = [0] * n
    if len(arrival_times) != n:
        raise ValueError("`arrival_times` must have the same length as `processes`")

    waiting_time = [0] * n
    turnaround_time = [0] * n
    completion_time = [0] * n

    for i in range(n):
        if i == 0:
            start = arrival_times[0]
        else:
            start = max(arrival_times[i], completion_time[i-1])

        waiting_time[i] = max(0, start - arrival_times[i])
        completion_time[i] = start + burst_times[i]
        turnaround_time[i] = completion_time[i] - arrival_times[i]

    print(f"{'Process':<8} {'Burst':<7} {'Arrival':<8} {'Waiting':<8} {'Turnaround':<10}")
    for i in range(n):
        print(f"{processes[i]:<8} {burst_times[i]:<7} {arrival_times[i]:<8} {waiting_time[i]:<8} {turnaround_time[i]:<10}")

    avg_waiting = sum(waiting_time) / n
    avg_turnaround = sum(turnaround_time) / n

    print("\nAverage Waiting Time:", avg_waiting)
    print("Average Turnaround Time:", avg_turnaround)
    return avg_waiting, avg_turnaround


if __name__ == '__main__':
    processes = ["P1", "P2", "P3"]
    burst_times = [5, 8, 5]
    # optional arrival_times; default is all zeros
    arrival_times = [0, 0, 0]

    fcfs(processes, burst_times, arrival_times)
def fcfs(processes, burst_times):
    n = len(processes)

    waiting_time = [0] * n
    turnaround_time = [0] * n

    # Waiting time for first process is 0
    waiting_time[0] = 0

    # Calculate waiting time
    for i in range(1, n):
        waiting_time[i] = waiting_time[i - 1] + burst_times[i - 1]

    # Calculate turnaround time
    for i in range(n):
        turnaround_time[i] = waiting_time[i] + burst_times[i]

    # Display results
    print("Process\tBurst Time\tWaiting Time\tTurnaround Time")
    for i in range(n):
        print(f"{processes[i]}\t\t{burst_times[i]}\t\t{waiting_time[i]}\t\t{turnaround_time[i]}")

    avg_waiting = sum(waiting_time) / n
    avg_turnaround = sum(turnaround_time) / n

    print("\nAverage Waiting Time:", avg_waiting)
    print("Average Turnaround Time:", avg_turnaround)


# Driver code
processes = ["P1", "P2", "P3"]
burst_times = [5, 8, 5]

fcfs(processes, burst_times)
