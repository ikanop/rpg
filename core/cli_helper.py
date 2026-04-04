import os
import sys

def clear():
    if sys.stdout.isatty():
        sys.stdout.write('\033c')
        sys.stdout.flush()
