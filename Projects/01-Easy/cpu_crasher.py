### CPU Crasher ###

import ctypes 

kernel32 = ctypes.windll.kernel32

while True:
    kernel32.CreateJobObjectW(None, None)

