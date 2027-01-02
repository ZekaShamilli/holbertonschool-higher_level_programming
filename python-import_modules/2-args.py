#!/usr/bin/python3
if __name__ == "__main__":
    import sys
    n = len(sys.argv) - 1
    print("{} arguments:".format(n))
    for i in range(1, n):
        print("{}: {}".format(i, sys.argv[i]))
