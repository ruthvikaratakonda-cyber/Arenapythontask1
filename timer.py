import time


class Timer:
    def __init__(self):
        self.start_time = None
        self.end_time = None

    # -----------------------------
    # Countdown Timer
    # -----------------------------
    def countdown(self, seconds):
        if seconds <= 0:
            print("Time must be greater than zero.")
            return

        print(f"Countdown started for {seconds} seconds")

        while seconds > 0:
            print(f"Time left: {seconds} seconds", end="\r")
            time.sleep(1)
            seconds -= 1

        print("\nTime's up!")

    # -----------------------------
    # Stopwatch
    # -----------------------------
    def start_stopwatch(self):
        if self.start_time is not None:
            print("Stopwatch already running.")
            return

        self.start_time = time.time()
        print("Stopwatch started.")

    def stop_stopwatch(self):
        if self.start_time is None:
            print("Stopwatch is not running.")
            return

        self.end_time = time.time()
        elapsed = self.end_time - self.start_time
        self.start_time = None

        print(f"Stopwatch stopped. Elapsed time: {elapsed:.2f} seconds")
        return elapsed
