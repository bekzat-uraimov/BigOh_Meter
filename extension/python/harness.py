"""Runs reference and user solutions, and reports raw timings and memory.

No browser code in here, so the same file runs in CPython for tests.
"""
import functools
import gc
import json
import math
import random
import sys
import tracemalloc
from collections import deque
from time import perf_counter

SAMPLE_SECONDS = 0.02
MAX_COPIED_ITEMS = 1_000_000
MAX_COPIED_NODES = 250_000  # Building and unlinking a node costs far more than copying a number.
FLOAT_TOLERANCE = 1e-5


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class RandomListNode:
    def __init__(self, x=0, next=None, random=None):
        self.val = x
        self.next = next
        self.random = random


class NextTreeNode:
    def __init__(self, val=0, left=None, right=None, next=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next


class GraphNode:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class QuadNode:
    def __init__(self, val=False, isLeaf=False, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight


class NaryNode:
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children


class MultiNode:
    def __init__(self, val, prev=None, next=None, child=None):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child


class NestedInteger:
    def __init__(self, value):
        self._value = [NestedInteger(v) for v in value] if isinstance(value, list) else value

    def isInteger(self):
        return not isinstance(self._value, list)

    def getInteger(self):
        return self._value if self.isInteger() else None

    def getList(self):
        return None if self.isInteger() else self._value


NODE_CLASSES = {
    "NaryNode": NaryNode,
    "MultiNode": MultiNode,
    "RandomListNode": RandomListNode,
    "NextTreeNode": NextTreeNode,
    "GraphNode": GraphNode,
    "QuadNode": QuadNode,
}


# Building arguments from plain JSON

def build_list(values, tail=None):
    head = tail
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def build_cyclic(data):
    values, pos = data
    nodes = [ListNode(v) for v in values]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    if pos >= 0:
        nodes[-1].next = nodes[pos]
    return nodes[0] if nodes else None


def build_random_list(pairs):
    nodes = [RandomListNode(v) for v, _ in pairs]
    for i, (_, r) in enumerate(pairs):
        nodes[i].next = nodes[i + 1] if i + 1 < len(nodes) else None
        nodes[i].random = None if r is None else nodes[r]
    return nodes[0] if nodes else None


def build_tree(values, cls=TreeNode):
    if not values or values[0] is None:
        return None
    root = cls(values[0])
    queue, i = deque([root]), 1
    while i < len(values):
        node = queue.popleft()
        if values[i] is not None:
            node.left = cls(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values):
            if values[i] is not None:
                node.right = cls(values[i])
                queue.append(node.right)
            i += 1
    return root


def build_graph(adjacency):
    nodes = [GraphNode(i + 1) for i in range(len(adjacency))]
    for node, near in zip(nodes, adjacency):
        node.neighbors = [nodes[j - 1] for j in near]
    return nodes[0] if nodes else None


def build_nary(values):
    """LeetCode's order: the root, null, then each node's children with a null after them."""
    if not values:
        return None
    root = NaryNode(values[0], [])
    queue, parent = deque(), root
    for v in values[2:]:
        if v is None:
            parent = queue.popleft()
        else:
            parent.children.append(NaryNode(v, []))
            queue.append(parent.children[-1])
    return root


def build_multilevel(values):
    """LeetCode's order: a level, null, then one null per skipped parent before its child level."""
    levels, i = [], 0
    while i < len(values):
        skip = 0
        while levels and values[i] is None:
            skip += 1
            i += 1
        row = []
        while i < len(values) and values[i] is not None:
            row.append(MultiNode(values[i]))
            i += 1
        i += 1
        for a, b in zip(row, row[1:]):
            a.next, b.prev = b, a
        if levels:
            levels[-1][skip].child = row[0]
        levels.append(row)
    return levels[0][0] if levels else None


def build_shared(data):
    """Two lists that end in the same nodes."""
    a, b, tail = data
    end = build_list(tail)
    return build_list(a, end), build_list(b, end)


def build_inside(data):
    values, i = data
    node = build_list(values)
    for _ in range(i):
        node = node.next
    return node


def copy_plain(x):
    return [copy_plain(y) for y in x] if type(x) is list else x


BUILDERS = {
    "ListNode": build_list,
    "ListNode[]": lambda lists: [build_list(v) for v in lists],
    "CyclicListNode": build_cyclic,
    "RandomListNode": build_random_list,
    "TreeNode": build_tree,
    "NextTreeNode": lambda v: build_tree(v, NextTreeNode),
    "GraphNode": build_graph,
    "NaryNode": build_nary,
    "MultiNode": build_multilevel,
    "ListNodeInside": build_inside,
    "NestedInteger[]": lambda items: [NestedInteger(v) for v in items],
}

# Values the solution cannot see. It asks for them through a function, as on LeetCode.
HIDDEN_TYPES = {"BadVersion", "GuessPick"}


NODE_TYPES = (ListNode, TreeNode, *NODE_CLASSES.values())


def unlink(roots):
    """Cut every link between nodes, so they are freed one by one.

    Python frees a chain by recursion, and a chain of about a thousand nodes overflows
    the browser's stack.
    """
    stack = [roots]
    while stack:
        x = stack.pop()
        if isinstance(x, (list, tuple)):
            stack.extend(x)
        elif isinstance(x, NODE_TYPES):
            links = vars(x)
            stack.extend(links.values())
            links.clear()


def find_node(root, val):
    stack = [root]
    while stack:
        node = stack.pop()
        if node:
            if node.val == val:
                return node
            stack += (node.right, node.left)
    raise ValueError(f"no node with value {val}")


def build_args(types, data):
    args = []
    for kind, value in zip(types, data):
        if kind == "TreeNodeRef":
            args.append(find_node(args[0], value))
        elif kind == "SharedLists":
            args.extend(build_shared(value))
        elif kind in HIDDEN_TYPES:
            continue
        else:
            args.append(BUILDERS.get(kind, copy_plain)(value))
    return args


# Turning results back into plain JSON

def dump_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


def dump_random_list(head):
    nodes, index = [], {}
    while head:
        index[id(head)] = len(nodes)
        nodes.append(head)
        head = head.next
    return [[n.val, index[id(n.random)] if n.random else None] for n in nodes]


def dump_tree(root):
    out, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        out.append(node.val if node else None)
        if node:
            queue += (node.left, node.right)
    while out and out[-1] is None:
        out.pop()
    return out


def dump_next_tree(root):
    """One list per level, following next pointers from each level's first node."""
    levels = []
    while root:
        row, first = [], None
        while root:
            row.append(root.val)
            first = first or root.left or root.right
            root = root.next
        levels.append(row)
        root = first
    return levels


def dump_graph(node):
    if not node:
        return []
    seen, stack = {node.val: node}, [node]
    while stack:
        for near in stack.pop().neighbors:
            if near.val not in seen:
                seen[near.val] = near
                stack.append(near)
    return [[n.val for n in seen[v].neighbors] for v in sorted(seen)]


def dump_quad(node):
    if node.isLeaf:
        return bool(node.val)
    return [dump_quad(c) for c in (node.topLeft, node.topRight, node.bottomLeft, node.bottomRight)]


def dump_multilevel(head):
    out, prev = [], None
    while head:
        broken = head.prev is not prev or head.child is not None
        out.append([head.val, "broken link"] if broken else head.val)
        prev, head = head, head.next
    return out


def dump_plain(x):
    if x is None or isinstance(x, (bool, int, float, str)):
        return x
    return [dump_plain(y) for y in x]


DUMPERS = {
    "ListNode": dump_list,
    "RandomListNode": dump_random_list,
    "TreeNode": dump_tree,
    "NextTreeNode": dump_next_tree,
    "GraphNode": dump_graph,
    "QuadNode": dump_quad,
    "MultiNode": dump_multilevel,
    "ListNodeInside": dump_list,
    "ListNodeRef": lambda node: node.val if node else None,
    "TreeNode[]": lambda roots: [dump_tree(r) for r in roots],
    "TreeNodeRef": lambda node: node.val if node else None,
}


def dump(kind, value):
    return DUMPERS.get(kind, dump_plain)(value)


# Comparing outputs

def order_key(x):
    return json.dumps(x)


def sort_outer(x):
    return sorted(x, key=order_key)


def sort_nested(x):
    return sort_outer([sort_outer(y) for y in x])


def close(a, b):
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(map(close, a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return math.isclose(a, b, rel_tol=FLOAT_TOLERANCE, abs_tol=FLOAT_TOLERANCE)
    return a == b


COMPARE = {
    "exact": lambda args, got, want: got == want,
    "sorted_list": lambda args, got, want: sort_outer(got) == sort_outer(want),
    "sorted_nested": lambda args, got, want: sort_nested(got) == sort_nested(want),
    "float": lambda args, got, want: close(got, want),
}


def fingerprint(args):
    """Describe args and everything reachable from them, to notice in-place changes."""
    seen, out, queue = {}, [], deque(args)
    while queue:
        x = queue.popleft()
        if x is None or isinstance(x, (bool, int, float, str)):
            out.append(x)
            continue
        if id(x) in seen:
            out.append(("ref", seen[id(x)]))
            continue
        seen[id(x)] = len(seen)
        if isinstance(x, list):
            out.append(("list", len(x)))
            queue.extend(x)
        else:
            out.append(("node", len(vars(x))))
            queue.extend(vars(x).values())
    return out


def count_items(x):
    return 1 + sum(map(count_items, x)) if isinstance(x, list) else 1


def python_cache_wrapper(fn, maxsize, typed, info):
    """Stand-in for the C lru_cache, whose recursion overflows the browser's stack."""
    cache = {}
    hits = misses = 0

    def wrapper(*args, **kwargs):
        nonlocal hits, misses
        key = args if not kwargs and not typed else functools._make_key(args, kwargs, typed)
        if key in cache:
            hits += 1
            if maxsize is not None:
                cache[key] = cache.pop(key)
            return cache[key]
        misses += 1
        value = fn(*args, **kwargs)
        if maxsize != 0:
            cache[key] = value
            if maxsize is not None and len(cache) > maxsize:
                del cache[next(iter(cache))]
        return value

    def cache_clear():
        nonlocal hits, misses
        cache.clear()
        hits = misses = 0

    wrapper.cache_info = lambda: info(hits, misses, maxsize, len(cache))
    wrapper.cache_clear = cache_clear
    return wrapper


class Bench:
    def __init__(self, pack, generator, sources, prelude, python_cache=False):
        if python_cache:
            functools._lru_cache_wrapper = python_cache_wrapper
        sys.setrecursionlimit(1_000_000)
        self.pack = pack
        self.types = [p["type"] for p in pack["params"]]
        self.has_nodes = any("Node" in kind for kind in [*self.types, pack["returns"]])
        self.base = {"__name__": "solution"}
        exec(compile(prelude, "prelude", "exec"), self.base)
        self.base.update(ListNode=ListNode, TreeNode=TreeNode, NestedInteger=NestedInteger)
        self.base.update(isBadVersion=self.is_bad_version, guess=self.guess)
        self.hidden = None
        for kind in [*self.types, pack["returns"]]:
            if kind in NODE_CLASSES:
                self.base["Node"] = NODE_CLASSES[kind]
        self.generator = {"__name__": "generator"}
        exec(compile(generator, "generator", "exec"), self.generator)
        # Compiled once, executed again for every sample.
        self.code = {k: compile(src, k, "exec") for k, src in sources.items()}
        self.inputs = {}

    def is_bad_version(self, version):
        return version >= self.hidden

    def guess(self, num):
        return (num < self.hidden) - (num > self.hidden)

    def cases(self, size):
        if size not in self.inputs:
            self.inputs = {size: self.generator["cases"](size, 1)}
        return self.inputs[size]

    def namespace(self, sol):
        ns = dict(self.base)
        exec(self.code[sol], ns)
        return ns

    def runner(self, sol):
        """Return a function that runs one prepared argument list."""
        ns = self.namespace(sol)
        if self.pack["kind"] == "design":
            cls = ns[self.pack["method"]]

            def run(calls):
                obj = cls(*calls[0][1])
                return [None] + [getattr(obj, name)(*args) for name, args in calls[1:]]
            return run
        if self.pack["kind"] == "iterator":
            cls = ns[self.pack["method"]]

            def drain(args):
                it, out = cls(*args), []
                while it.hasNext():
                    out.append(it.next())
                return out
            return drain
        if self.pack["kind"] == "codec":
            cls = ns[self.pack["method"]]
            return lambda args: cls().deserialize(cls().serialize(*args))
        cls, method = ns["Solution"], self.pack["method"]
        return lambda args: getattr(cls(), method)(*args)

    def prepare(self, data):
        if self.pack["kind"] == "design":
            ops, args = data
            first = build_args(self.types, args[0])
            return [(ops[0], first)] + [(op, copy_plain(a)) for op, a in zip(ops[1:], args[1:])]
        for kind, value in zip(self.types, data):
            if kind in HIDDEN_TYPES:
                self.hidden = value
        return build_args(self.types, data)

    def output(self, sol, data):
        args = self.prepare(data)
        got = self.runner(sol)(args)
        where, _, name = self.pack["result"].partition(":")
        if where == "return":
            out = dump(self.pack["returns"], got)
        else:
            i = [p["name"] for p in self.pack["params"]].index(name)
            after = dump(self.types[i], args[i])
            out = after if where == "arg" else [got, after[:got]]
        self.release([args, got])
        return out

    def release(self, values):
        if self.has_nodes:
            unlink(values)

    def same(self, data, got, want):
        rule = self.pack["compare"]
        if rule.startswith("custom:"):
            return self.generator[rule[7:]](data, got, want)
        return COMPARE[rule](data, got, want)

    def check(self, sol):
        self.runner(sol)  # A missing import or name shows up here, as an error and not a wrong answer.
        want_from = self.pack["baseline"]
        for data in self.generator["edge_cases"]() + self.cases(self.pack["sizes"][0]):
            want = self.output(want_from, data)
            try:
                got = self.output(sol, data)
            except Exception as e:
                return {"ok": False, "raised": f"{type(e).__name__}: {e}", "input": short(data)}
            try:
                if self.same(data, got, want):
                    continue
            except Exception:
                pass  # An answer of the wrong type can break a checker. It is still a wrong answer.
            return {"ok": False, "input": short(data), "got": short(got), "want": short(want)}
        return {"ok": True}

    def copy_limit(self, cases):
        most = MAX_COPIED_NODES if self.has_nodes else MAX_COPIED_ITEMS
        return max(1, most // sum(map(count_items, cases)))

    def time_batch(self, run, batch):
        """Time every call. Results made of nodes are returned, because they need unlinking."""
        kept = []
        keep = kept.append if self.has_nodes else id
        gc.collect()
        gc.disable()
        try:
            start = perf_counter()
            for args in batch:
                keep(run(args))
            return perf_counter() - start, kept
        finally:
            gc.enable()

    def calibrate(self, sol, size):
        """Find how many calls make one sample long enough, and if inputs get changed."""
        cases = self.cases(size)
        run = self.runner(sol)
        batch = [self.prepare(d) for d in cases]
        before = [fingerprint(flat(a)) for a in batch]
        first, kept = self.time_batch(run, batch)
        mutates = before != [fingerprint(flat(a)) for a in batch]
        self.release([batch, kept])
        limit = self.copy_limit(cases)
        reps, took = 1, first
        while took < SAMPLE_SECONDS:
            grow = SAMPLE_SECONDS * 1.2 / max(took, 1e-6)
            reps = math.ceil(reps * min(max(grow, 1.5), 50))
            if mutates and reps > limit:
                reps = limit
                break
            took = self.sample(sol, size, reps, mutates)["seconds"]
        return {"reps": reps, "seconds": took, "first": first, "mutates": mutates}

    def sample(self, sol, size, reps, fresh):
        cases = self.cases(size)
        if fresh:
            reps = min(reps, self.copy_limit(cases))
            batch = [self.prepare(d) for _ in range(reps) for d in cases]
        else:
            batch = [self.prepare(d) for d in cases] * reps
        took, kept = self.time_batch(self.runner(sol), batch)
        self.release([batch, kept])
        return {"seconds": took, "perCall": took / reps}

    def memory(self, sol, size):
        run = self.runner(sol)
        batch = [self.prepare(d) for d in self.cases(size)]
        peak = 0
        for args in batch:
            gc.collect()
            tracemalloc.start()
            try:
                kept = run(args)
                peak = max(peak, tracemalloc.get_traced_memory()[1])
            finally:
                tracemalloc.stop()
            self.release([args, kept])
        return {"bytes": peak}


def flat(prepared):
    """Design inputs are (name, args) pairs; only the args can be changed."""
    if prepared and isinstance(prepared[0], tuple):
        return [args for _, args in prepared]
    return prepared


def short(x, limit=300):
    text = json.dumps(x, default=str)
    return text if len(text) <= limit else text[:limit] + "..."


bench = None


def handle(message: str) -> str:
    """Single entry point for the worker: JSON request in, JSON reply out."""
    global bench
    req = json.loads(message)
    op = req.pop("op")
    try:
        if op == "load":
            bench = Bench(**req)
            return "{}"
        return json.dumps(getattr(bench, op)(**req))
    except Exception as e:
        return json.dumps({"error": f"{type(e).__name__}: {e}"[:500]})
