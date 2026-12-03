# Python file to demonstrate parallel operations using
# the threading and concurrent.features modules


import time
import threading
from concurrent.futures import ThreadPoolExecutor


"""
Program to compare a normal for loop with a parallel for loop.
"""


def display_number(n):
    """
    Display a number and the ID of the thread executing it.
    """
    thread_id = threading.get_ident()

    print(f"{n:02d} executed by thread with id {thread_id}")

    time.sleep(0.1)  # Put the thread to sleep for 0.1 seconds


def main():

    # -----------------------------------------
    # Normal for loop
    # -----------------------------------------

    normal_start_time = time.perf_counter()

    print("Displaying the first 50 numbers using a normal for loop:")
    print("-" * 60)

    for n in range(1, 51):
        display_number(n)

    normal_end_time = time.perf_counter()

    print("-" * 60)

    normal_execution_time = (
        normal_end_time - normal_start_time
    ) * 1000

    print(
        f"Normal for loop execution time: "
        f"{normal_execution_time:.2f} ms\n"
    )


    # -----------------------------------------
    # Parallel for loop
    # -----------------------------------------

    parallel_start_time = time.perf_counter()

    print("Displaying the first 50 numbers using a parallel for loop:")
    print("-" * 60)

    # Create a thread pool with multiple worker threads
    with ThreadPoolExecutor(max_workers=10) as executor:

        # Submit all 50 operations to the thread pool
        executor.map(display_number, range(1, 51))

    parallel_end_time = time.perf_counter()

    print("-" * 60)

    parallel_execution_time = (
        parallel_end_time - parallel_start_time
    ) * 1000

    print(
        f"Parallel for loop execution time: "
        f"{parallel_execution_time:.2f} ms\n"
    )


if __name__ == "__main__":
    main()
