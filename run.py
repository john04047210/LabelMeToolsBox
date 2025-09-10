import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from labelme import __main__


if __name__ == "__main__":
    __main__.main()

