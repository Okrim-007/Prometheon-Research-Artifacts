import time

class Timer:
    def __init__(self):
        self.start_time = time.time()
    
    def elapsed_time(self):
        return int((time.time() - self.start_time) * 1000)

def elapsed_time(start_time):
    return int((time.time() - start_time) * 1000)
