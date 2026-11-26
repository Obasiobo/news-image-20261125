"""Hand the finished front page to the grader.

The newspaper image is already rendered and sits beside this file as
entry.png. This program only copies those bytes to the output path the
grader expects. It draws nothing, fetches nothing, and changes nothing.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dest = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    folder = os.path.dirname(dest)
    if folder:
        os.makedirs(folder, exist_ok=True)
    shutil.copyfile(src, dest)
    print("wrote", dest)


if __name__ == "__main__":
    main()
