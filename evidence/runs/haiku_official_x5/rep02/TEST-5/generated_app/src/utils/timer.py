import time

class Timer:
    def __init__(self):
        self.start_time = None
        self.end_time = None
    
    def start(self):
        self.start_time = time.time()
    
    def stop(self):
        self.end_time = time.time()
    
    def elapsed_time(self):
        if self.start_time is None:
            return 0
        return time.time() - self.start_time

def elapsed_time(start_time):
    return time.time() - start_time
