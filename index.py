# static_distribution.py

import multiprocessing as mp
import time


def worker(worker_id, tasks):
    start = time.time()

    for task in tasks:
        print(f"Worker {worker_id} processing task {task}")
        time.sleep(0.2)

    end = time.time()

    print(
        f"Worker {worker_id} finished "
        f"{len(tasks)} tasks in {end-start:.2f} seconds"
    )


if __name__ == "__main__":

    total_tasks = list(range(1, 21))

    # Distribusi tidak merata
    distribution = [
        total_tasks[:8],      # Worker 1 → 8 task
        total_tasks[8:14],    # Worker 2 → 6 task
        total_tasks[14:18],   # Worker 3 → 4 task
        total_tasks[18:]      # Worker 4 → 2 task
    ]

    processes = []

    start_time = time.time()

    for i, tasks in enumerate(distribution):
        p = mp.Process(
            target=worker,
            args=(i + 1, tasks)
        )
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    end_time = time.time()

    print("\n=== STATIC UNEVEN DISTRIBUTION ===")
    print(f"Total Execution Time: {end_time-start_time:.2f} seconds")