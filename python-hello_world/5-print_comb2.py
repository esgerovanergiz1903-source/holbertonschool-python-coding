#!/usr/bin/python3
for i range(100):
    print("{}{}".format(i // 10, i % 10), end=", " if i < 99 else "\n")
