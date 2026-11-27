import hashlib
import itertools
import json
from pathlib import Path


def live_by_pruning(vertex_count, edges):
    live = set(range(vertex_count))
    while True:
        reduced = {vertex for vertex in live if any((vertex, target) in edges for target in live)}
        if reduced == live:
            return live
        live = reduced


def live_by_reachability(vertex_count, edges):
    reachable = [[(source, target) in edges for target in range(vertex_count)] for source in range(vertex_count)]
    for intermediate in range(vertex_count):
        for source in range(vertex_count):
            for target in range(vertex_count):
                reachable[source][target] |= reachable[source][intermediate] and reachable[intermediate][target]
    cyclic = {vertex for vertex in range(vertex_count) if reachable[vertex][vertex]}
    return {source for source in range(vertex_count) if source in cyclic or any(reachable[source][target] for target in cyclic)}


def joint_path_words(vertex_count, edges, labels, markers, selected_marker, length):
    live = live_by_pruning(vertex_count, edges)
    initial = {vertex for vertex in live if markers[vertex] == selected_marker}
    if length == 0:
        return {()} if initial else set()
    paths = {(vertex,) for vertex in initial}
    for depth in range(1, length):
        paths = {path + (target,) for path in paths for target in live if (path[-1], target) in edges}
    joint = {tuple((labels[vertex], markers[vertex]) for vertex in path) for path in paths}
    return {tuple(symbol[0] for symbol in word) for word in joint}


def projected_words(vertex_count, edges, labels, markers, selected_marker, length):
    live = live_by_reachability(vertex_count, edges)
    initial = {vertex for vertex in range(vertex_count) if markers[vertex] == selected_marker}
    accepted = set()
    for word in itertools.product((0, 1), repeat=length):
        states = initial
        for position, symbol in enumerate(word):
            if position:
                states = {target for source in states for target in range(vertex_count) if (source, target) in edges}
            states = {vertex for vertex in states if labels[vertex] == symbol}
        if states & live:
            accepted.add(word)
    return accepted


def graph_checks():
    cases = 0
    comparisons = 0
    for vertex_count in range(3):
        possible_edges = tuple(itertools.product(range(vertex_count), repeat=2))
        for edge_bits in itertools.product((0, 1), repeat=len(possible_edges)):
            edges = {edge for edge, present in zip(possible_edges, edge_bits) if present}
            for labels in itertools.product((0, 1), repeat=vertex_count):
                for markers in itertools.product((0, 1), repeat=vertex_count):
                    for selected_marker in (0, 1):
                        cases += 1
                        for length in range(7):
                            actual = joint_path_words(vertex_count, edges, labels, markers, selected_marker, length)
                            expected = projected_words(vertex_count, edges, labels, markers, selected_marker, length)
                            assert actual == expected, (vertex_count, edges, labels, markers, selected_marker, length)
                            comparisons += 1
    assert cases == 530 and comparisons == 3710
    return {"marked_graph_cases": cases, "word_lengths": [0, 6], "vertex_counts": [0, 2], "language_set_comparisons": comparisons, "infinite_path_prefix_rule": "A prefix is included exactly when its final vertex can reach a directed cycle."}


def saturated_image_checks():
    cases = 0
    for domain_size in range(4):
        domain = tuple(range(domain_size))
        for values in itertools.product((0, 1), repeat=domain_size):
            for component_bits in itertools.product((0, 1), repeat=domain_size):
                component = {point for point in domain if component_bits[point]}
                for subset_bits in itertools.product((0, 1), repeat=len(component)):
                    selected = {point for point, included in zip(sorted(component), subset_bits) if included}
                    for section_bits in itertools.product((0, 1), repeat=2):
                        section = {value for value in (0, 1) if section_bits[value]}
                        restricted = {point for point in component if values[point] in section}
                        left = {values[point] for point in selected & restricted}
                        right = {values[point] for point in selected} & section
                        assert left == right
                        cases += 1
    assert cases == 1036
    return {"finite_instances": cases, "domain_sizes": [0, 3], "observation_codomain_size": 2, "identity": "phi(W intersect Y0) = phi(W) intersect S0, where W is contained in Q and Y0 = Q intersect phi^-1(S0)."}


def main():
    root = Path(__file__).resolve().parent
    manifest_path = root / "SHA256SUMS.json"
    manifest = json.loads(manifest_path.read_text())
    for record in manifest["files"]:
        content = (root / record["path"]).read_bytes()
        assert len(content) == record["bytes"], record["path"]
        assert hashlib.sha256(content).hexdigest() == record["sha256"], record["path"]
    metadata = json.loads((root / "metadata.json").read_text())
    assert metadata["license"] == "cc-by-4.0"
    assert [creator["name"] for creator in metadata["creators"]] == ["Haobo Ma", "Wenlin Zhang"]
    assert metadata["problem_ids"] == ["peng-2026-zero-dimensional-shadowing-extension"]
    print(json.dumps({"status": "pass", "file_digests_checked": len(manifest["files"]), "marked_graph_encodings": graph_checks(), "saturated_image_identity": saturated_image_checks(), "scope": "Finite encoding identities and source-file integrity. The topological existence theorem is established by the written argument and the cited formal declarations."}, indent=2))


if __name__ == "__main__":
    main()
