"""Turn a source label such as "O(n * k), k = groups" into a short label and a cost in n."""
import re

COST = {
    "O(1)": "1", "O(log n)": "log2(n)", "O(log x)": "log2(n)", "O(log^2 n)": "log2(n)**2", "O(sqrt(n))": "n**.5",
    "O(sqrt(c))": "n**.5", "O(h)": "log2(n)", "O(n log n)": "n*log2(n)", "O(n log(max))": "n", "O(n log(sum))": "n",
    "O(n log(max pile))": "n", "O(n * h)": "n*log2(n)", "O((m + n) * h)": "n*log2(n)", "O(n^2)": "n**2",
    "O(n^2 * L)": "n**2", "O((m + n)^2)": "n**2", "O(m * n)": "n**2", "O(n * k)": "n**2", "O(k * n)": "n**2",
    "O(n * m log m)": "n**2*log2(n)", "O(n^3)": "n**3", "O(n^4)": "n**4", "O(V * E)": "n**2", "O(V * (V + E))": "n**2",
    "O(n * E)": "n**2", "O(n * d)": "n**2", "O(n * sqrt(n))": "n**1.5", "O(n * distinct)": "n**2",
    "O(n^2 log n)": "n**2*log2(n)", "O(n log n * L)": "n*log2(n)", "O(E log E)": "n*log2(n)", "O(E log V)": "n*log2(n)",
    "O(L)": "1", "O(distinct)": "1", "O(log(n - k) + k)": "n", "O(n^2 * L * 26)": "n**2", "O(26 * n^2)": "n**2",
    "O(n^2 * 26)": "n**2", "O(n^2 * m)": "n**2", "O(n^2 * emails)": "n**2", "O(L * n log n)": "n*log2(n)",
    "O((n + k) * n)": "n**2", "O(time * 26 log 26)": "n", "O(dividend / divisor)": "n", "O(|b|)": "n",
    "O(min(m, n) * (m + n))": "n**2", "O(n log log n)": "n", "O(m * n * min(m, n))": "n**3", "O(n^2 * k)": "n**2", "O(n * width)": "n**1.5",
}
# With cells as the unit, a side is the square root of n.
CELL_COST = {
    "O(1)": "1", "O(n)": "n**.5", "O(m)": "n**.5", "O(k)": "n**.5", "O(m + n)": "n**.5", "O(m * n)": "n", "O(n^2)": "n", "O((m * n)^2)": "n**2",
    "O(n^4)": "n**2", "O(m^2 * n^2)": "n**2", "O(m * n * (m + n))": "n**1.5", "O(m^2 * n)": "n**1.5",
    "O(n^3)": "n**1.5", "O(m * n log(m * n))": "n*log2(n)", "O(n log(max - min))": "n**.5", "O(k * m * n)": "n**1.5",
    "O(m log n + m log k)": "n**.5*log2(n)",
}
FIXED_SIZE = {"26", "10", "30", "81", "100", "1000", "3000", "alphabet", "10^4", "set bits", "range", "32"}
LINEAR = {
    "n", "m", "k", "m + n", "n + m", "V", "E", "V + E", "n + E", "n + k", "n + 100", "n + 1000", "n + range", "n + max",
    "width", "output", "total characters", "total", "sum", "target", "max", "amount", "d", "n * L", "h * width", "n * a(n)",
    "min(m, n)", "min(n, k)", "total * log", "total * L", "26 * n", "3 * n", "n * alphabet", "n * L^2", "c", "answer",
    "depth", "high - low", "N * L", "n + d log d", "n log n + L log n",
}


def shorten(text):
    """Keep the first O(...) and "per call". The rest is a remark."""
    depth = 0
    for i, ch in enumerate(text):
        depth += (ch == "(") - (ch == ")")
        if ch == ")" and not depth:
            return text[:i + 1], " per call" if re.search(r"\bper (call|query|get|push|add|change)\b", text) else ""
    raise ValueError(f"no O(...) in {text!r}")


def cost(label, unit):
    if unit == "cells" and label in CELL_COST:
        return CELL_COST[label]
    inside = label[2:-1]
    if label not in COST and inside in FIXED_SIZE:
        return "1"
    if label not in COST and inside in LINEAR:
        return "n"
    return COST.get(label)


def read(text, unit, output):
    """Return (label, cost). output is the label of the output's size, or None."""
    label, per_call = shorten(text)
    if per_call:
        inner = {"1": "n", "log n": "n*log2(n)", "log k": "n*log2(n)"}.get(label[2:-1], "n**2")
        return label + per_call, inner
    if "besides" in text and output and label in ("O(1)", "O(h)", "O(log n)"):
        label = output
    return label, cost(label, unit)
