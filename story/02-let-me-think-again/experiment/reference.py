"""Dense scalar reference. Reads the fixture only, then rolls its own state."""

import math


class Reference:
    def __init__(self, db):
        self.width, self.epsilon = db.execute("SELECT * FROM block_parameter").fetchone()
        self.embeddings = {(t, i): v for t, i, v in db.execute("SELECT * FROM token_embedding")}
        self.positions = {(p, i): v for p, i, v in db.execute("SELECT * FROM position_embedding")}
        self.weights = {(k, i, j): v for k, i, j, v in db.execute("SELECT * FROM weight")}
        self.biases = {(k, i): v for k, i, v in db.execute("SELECT * FROM bias")}
        self.norms = {(k, i): (g, b) for k, i, g, b in db.execute("SELECT * FROM norm_parameter")}

    def initial(self, sequence):
        return [[self.embeddings[token, i] + self.positions[pos, i]
                 for i in range(self.width)] for pos, token in enumerate(sequence)]

    def linear(self, rows, layer, width):
        return [[math.fsum(value * self.weights.get((layer, i, j), 0.0)
                           for i, value in enumerate(row)) + self.biases.get((layer, j), 0.0)
                 for j in range(width)] for row in rows]

    def normalize(self, rows, stage):
        result = []
        for row in rows:
            mean = math.fsum(row) / self.width
            centered = [value - mean for value in row]
            scale = math.sqrt(math.fsum(value ** 2 for value in centered) / self.width
                              + self.epsilon)
            parameters = [self.norms[stage, i] for i in range(self.width)]
            result.append([(value / scale) * gain + shift
                           for value, (gain, shift) in zip(centered, parameters)])
        return result

    def block(self, state):
        q, k, v = (self.linear(state, layer, self.width) for layer in ("q", "k", "v"))
        dot = [[math.fsum(a * b for a, b in zip(query, key)) for key in k[:pos + 1]]
               for pos, query in enumerate(q)]
        score = [[value / math.sqrt(self.width) for value in row] for row in dot]
        numerator = [[math.exp(value - max(row)) for value in row] for row in score]
        attention = [[value / math.fsum(row) for value in row] for row in numerator]
        context = [[math.fsum(weight * v[j][i] for j, weight in enumerate(row))
                    for i in range(self.width)] for row in attention]
        projected = self.linear(context, "o", self.width)
        residual1 = add(state, projected)
        norm1 = self.normalize(residual1, 1)
        ff_up = self.linear(norm1, "up", 5)
        ff_relu = [[max(value, 0.0) for value in row] for row in ff_up]
        ff_down = self.linear(ff_relu, "down", self.width)
        residual2 = add(norm1, ff_down)
        return {
            "embedded": state, "q": q, "k": k, "v": v,
            "dot": dot, "score": score, "numerator": numerator, "weight": attention,
            "context": context, "projected": projected, "residual1": residual1,
            "norm1": norm1, "ff_up": ff_up, "ff_relu": ff_relu, "ff_down": ff_down,
            "residual2": residual2, "block_output": self.normalize(residual2, 2),
        }


def add(left, right):
    return [[a + b for a, b in zip(x, y)] for x, y in zip(left, right)]
