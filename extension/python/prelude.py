"""Names a LeetCode Python submission can use without importing them."""
import bisect
import builtins
import collections
import copy
import datetime
import functools
import heapq
import itertools
import math
import operator
import random
import re
import statistics
import string
import sys
import typing

from bisect import *
from collections import *
from copy import deepcopy
from functools import *
from heapq import *
from itertools import *
from math import *
from operator import *
from random import randint, choice, shuffle, randrange
from string import *
from typing import *

# Some star imports hide a module behind a function of the same name.
import bisect
import copy
import datetime
import string

# The star imports above replace pow, abs and others with narrower versions.
for _name in dir(builtins):
    if not _name.startswith("_"):
        globals().pop(_name, None)
