from collections import deque

Node = tuple[int, int]

OFFSETS = {
    (-1, 0),
    (0, 1),
    (1, 0),
    (0, -1),
}

TRACES = {
    "|": {(-1, 0), (1, 0)},
    "-": {(0, -1), (0, 1)},
    "F": {(0, 1), (1, 0)},
    "7": {(0, -1), (1, 0)},
    "L": {(-1, 0), (0, 1)},
    "J": {(-1, 0), (0, -1)},
}

TRACES_BY_OFFSETS = {frozenset(offsets): trace for trace, offsets in TRACES.items()}

TRACE_COSTS = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


class Solver:
    def __init__(self, lines: list[str]):
        self.grid = [list(line.strip()) for line in lines if line.strip()]
        self.R = len(self.grid)
        self.C = len(self.grid[0])

        # Traces only
        self.nodes = {
            (r, c)
            for r in range(self.R)
            for c in range(self.C)
            if self.grid[r][c] != "#"
        }

        self.connected = {node: set() for node in self.nodes}

        self.undecided = {
            node: {
                (node[0] + dr, node[1] + dc)
                for dr, dc in OFFSETS
                if (node[0] + dr, node[1] + dc) in self.nodes
            }
            for node in self.nodes
        }

        self.pending = deque(self.nodes)

    def initialize_connections(self):
        for r, c in self.nodes:
            trace = self.grid[r][c]

            if trace not in TRACES:
                continue

            a = (r, c)

            for b in list(self.undecided[a]):
                offset = (b[0] - r, b[1] - c)
                should_connect = offset in TRACES[trace]

                self.decide_edge(a, b, should_connect)

        self.repair()

    def decide_edge(self, a: Node, b: Node, should_connect: bool):
        if b not in self.undecided[a]:
            return

        self.undecided[a].remove(b)
        self.undecided[b].remove(a)

        if should_connect:
            self.connected[a].add(b)
            self.connected[b].add(a)

        self.pending.extend((a, b))

    def repair(self):
        while self.pending:
            a = self.pending.popleft()

            if len(self.connected[a]) == 2:
                should_connect = False
            elif len(self.connected[a]) + len(self.undecided[a]) == 2:
                should_connect = True
            else:
                continue

            for b in list(self.undecided[a]):
                self.decide_edge(a, b, should_connect)

    def find_components(self):
        component_of = {}
        component_sizes = {}

        for start in self.nodes:
            if start in component_of:
                continue

            stack = [start]
            component_of[start] = start
            size = 0

            while stack:
                a = stack.pop()
                size += 1

                for b in self.connected[a]:
                    if b not in component_of:
                        component_of[b] = start
                        stack.append(b)

            component_sizes[start] = size

        return component_of, component_sizes

    def calculate_cost(self):
        total = 0

        for r, c in self.nodes:
            a = (r, c)

            if len(self.connected[a]) != 2:
                continue

            offsets = {(b[0] - r, b[1] - c) for b in self.connected[a]}

            trace = TRACES_BY_OFFSETS[frozenset(offsets)]
            self.grid[r][c] = trace

            total += TRACE_COSTS[trace] * (1 + r + 1000 * c)

        return total

    def solve_part2(self):
        while True:
            component_of, component_sizes = self.find_components()
            changed = False

            for a in self.nodes:
                for b in list(self.undecided[a]):
                    if a > b:
                        continue

                    same_component = component_of[a] == component_of[b]

                    component_is_complete = component_sizes[component_of[a]] == len(
                        self.nodes
                    )

                    if same_component and not component_is_complete:
                        self.decide_edge(a, b, False)
                        changed = True

            if not changed:
                break

            self.repair()

    def solve(self, part2=False):
        self.initialize_connections()

        if part2:
            self.solve_part2()

        return self.calculate_cost()
