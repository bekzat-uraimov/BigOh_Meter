import random


def make(n, R):
    w = 3 if n < 20 else 1000
    return [["ParkingSystem"] + ["addCar"] * n, [[R.randint(0, w) if n < 20 else w for _ in range(3)]] + [[R.randint(1, 3)] for _ in range(n)]]


def cases(size, seed):
    args = make(size, random.Random(seed))
    return [args]


def small(seed):
    R = random.Random(seed)
    args = make(R.randint(1, 8), R)
    return args


def edge_cases():
    return [small(seed) for seed in range(40)]
