import ast


import random
import re
import subprocess
import sys
import tempfile
import unittest
from collections import deque

from datetime import datetime, timedelta, timezone
from functools import lru_cache
from pathlib import Path

sys.dont_write_bytecode = True
entry = Path(__file__).resolve().parents[1] / "main.py"
sys.path.insert(0, str(entry.parent))
import main as git
STAMP = datetime(2025, 1, 1, tzinfo=timezone.utc)


def ids(commits):
    return [commit.hash for commit in commits]


def cli(lines, cwd=None):
    run = subprocess.run(
        [sys.executable, "-X", "utf8", str(entry)],
        input="\n".join(lines) + "\n",
        capture_output=True, encoding="utf-8", cwd=cwd, timeout=20, check=True,
    )
    assert run.stderr == "", run.stderr
    return run.stdout


class TestMiniGit(unittest.TestCase):
    def test_author_option_and_literal_keyword(self):
        output = cli(['init Ada', 'commit "tag --author=Bob"', 'init Bob',
                      'commit "other"', 'search "--author=Bob"', 'search --author="Bob"', 'exit'])
        groups = [re.findall(r"commit ([0-9a-f]+) \(", section)
                  for section in output.split("mini-git> ") if section.startswith("commit ")]
        self.assertEqual(groups, [["00000001"], ["00000002"]])

    def test_reference_flow_through_entry_point(self):
        output = cli([
            'iNiT "Alice Kim"', 'branch island', 'commit "Initial commit"',
            'branch feature', 'switch feature', 'init "Bora Park"',
            'commit "Add login feature"', 'switch main', 'init "Ada Lee"',
            'commit "Add payment feature"', 'merge feature', 'log',
            'path 00000001 00000004', 'ancestors 00000004', 'search "LOGIN FEATURE"',
            'search --author="Ada Lee"', 'log --sort-by=date', 'log --sort-by=author',
            'switch island', 'commit "Independent root"', 'path 00000001 00000005',
            'path 00000005 00000005', 'ancestors 00000005', 'QuIt', 'commit ignored',
        ])
        display_groups = [re.findall(r"commit ([0-9a-f]+) \(", group)
                          for group in output.split("mini-git> ") if group.startswith("commit ")]
        self.assertEqual(display_groups, [
            ["00000001", "00000002", "00000003", "00000004"],
            ["00000002"], ["00000003", "00000004"],
            ["00000001", "00000002", "00000003", "00000004"],
            ["00000003", "00000004", "00000001", "00000002"],
        ])
        for expected in (
            "Path: 00000001 -> 00000002 -> 00000004",
            "Ancestors: 00000003, 00000001, 00000002",
            "No path", "Path: 00000005", "No ancestors",
            "[island 00000005] Independent root",
            "(Alice Kim,", "(Bora Park,", "Updated current user.",
        ):
            self.assertIn(expected, output)
        self.assertNotIn("ignored", output)

    def test_invalid_inputs_recover(self):
        output = cli([
            'commit x', 'exit extra', 'init "bad', 'init ""', 'gibberish',
            'init "한글 이름"', 'log', 'switch absent', 'branch main', 'branch empty',
            'merge empty', 'commit "Keep # and \' single quote"', 'merge main',
            'log --sort-by=message', 'path 00000001 bad', 'ancestors bad',
            'search --author=', 'search --unsupported', 'search ignored',
            'branch too many', 'benchmark 0', 'benchmark x', 'commit okay', 'exit',
        ])
        for expected in (
            "Repository not initialized", "Unknown command: GIBBERISH",
            "Current user: 한글 이름", "No commits", "Unknown branch: absent",
            "Branch already exists: main", "Cannot merge without two commits",
            "Cannot merge identical tips", "Unknown commit: bad", "No matches",
            "[main 00000001] Keep # and ' single quote", "[main 00000002] okay",
        ):
            self.assertIn(expected, output)
        self.assertEqual(output.count("Invalid args"), 9)

    def test_branch_and_merge_invariants(self):
        repo = git.Repository()
        repo.init("A")
        first = repo.commit("root")
        repo.branch("feature")
        repo.switch("feature")
        repo.init("B")
        self.assertEqual(repo.current_branch, "feature")
        second = repo.commit("child")
        repo.switch("main")
        merge = repo.merge("feature")
        self.assertEqual(first.parents, ())
        self.assertEqual(second.parents, (first.hash,))
        self.assertEqual(merge.parents, (first.hash, second.hash))
        self.assertEqual(repo.branches, {"main": merge.hash, "feature": second.hash})
        self.assertEqual(list(repo.index.by_author("A")), [first.hash])
        self.assertEqual(list(repo.index.by_author("B")), [second.hash, merge.hash])
        self.assertEqual(list(repo.index.by_keyword("merge", repo.graph)), [merge.hash])
        self.assertEqual(set(repo.graph.ancestors(merge.hash)), {first.hash, second.hash})

    def test_phrase_postings_and_option_like_tokens(self):
        output = cli([
            'init X', 'commit "add LOGIN feature, login"', 'commit "feature LOGIN"',
            'commit "LOGIN login login"', 'commit "Enable --quiet mode"',
            'search "LOGIN feature,"', 'search "login feature"', 'search "login login login"',
            'search login', 'search "--quiet mode"', 'search --author=x', 'exit',
        ])
        searches = output.split("mini-git> ")[6:12]
        self.assertEqual([re.findall(r"commit ([0-9a-f]+) \(", section) for section in searches],
                         [["00000001"], [], ["00000003"],
                          ["00000001", "00000002", "00000003"], ["00000004"], []])

    def test_index_does_not_inspect_unrelated_messages(self):
        class ReadOnlyCandidates:
            def get(self, commit_hash):
                assert commit_hash == "00000002", commit_hash
                return repo.graph.get(commit_hash)

        repo = git.Repository()
        repo.init("x")
        repo.commit("common filler")
        candidate = repo.commit("rare common")
        repo.commit("rare filler")
        self.assertEqual(list(repo.index.by_keyword("rare common", ReadOnlyCandidates())),
                         [candidate.hash])

    def test_topology_and_stable_sort_keys_are_independent(self):
        repo = git.Repository()
        for cid, author, seconds, parents in (
            ("01", "C", 5, ()), ("02", "A", 10, ("01",)),
            ("03", "A", 1, ()), ("04", "A", 10, ("02", "03")),
        ):
            repo.graph.add(git.Commit(cid, "log", author, STAMP + timedelta(seconds=seconds), parents))
        topology = ids(repo.log())
        self.assertEqual([topology[0], topology[-1]], ["01", "04"])
        self.assertCountEqual(topology[1:-1], ["02", "03"])
        self.assertEqual(ids(repo.log("date")), ["03", "01", "02", "04"])
        self.assertEqual(ids(repo.log("author")), ["02", "03", "04", "01"])
        with self.assertRaises(git.CommandError):
            repo.graph.add(git.Commit("05", "invalid", "A", STAMP, ("05",)))
        self.assertNotIn("05", repo.graph.commits)

    def test_bfs_lexicographic_against_exhaustive_shortest_paths(self):
        rng = random.Random(135)
        for _ in range(40):
            graph = git.CommitGraph()
            nodes = [f"{i:08x}" for i in range(10)]
            neighbors = {node: set() for node in nodes}
            for i, node in enumerate(nodes):
                parents = tuple(rng.sample(nodes[:i], rng.randrange(min(3, i) + 1)))
                graph.add(git.Commit(node, "", "A", STAMP, parents))
                for parent in parents:
                    neighbors[node].add(parent)
                    neighbors[parent].add(node)
            order = {node.hash: i for i, node in enumerate(graph.topological_order())}
            for current in nodes:
                for parent in graph.get(current).parents:
                    self.assertLess(order[parent], order[current])
                for target in nodes:
                    queue = deque([[current]])
                    candidates = []
                    while queue:
                        path = queue.popleft()
                        if candidates and len(path) > len(candidates[0]):
                            break
                        if path[-1] == target:
                            candidates.append(path)
                            continue
                        queue.extend(path + [node] for node in neighbors[path[-1]] if node not in path)
                    expected = min(candidates, key="->".join, default=None)
                    self.assertEqual(graph.shortest_path(current, target), expected)

    def test_iterative_traversal_on_long_history(self):
        repo = git.Repository()
        repo.init("A")
        first = repo.commit("root")
        for _ in range(1300):
            last = repo.commit("child")
        self.assertEqual(len(repo.graph.ancestors(last.hash)), 1300)
        self.assertEqual(len(repo.graph.shortest_path(last.hash, first.hash)), 1301)
        self.assertEqual(len(list(repo.log())), 1301)

    def test_sorts_preserve_ties_and_input(self):
        rng = random.Random(12)
        for length in (0, 1, 2, 3, 17, 63, 64, 100):
            values = [(rng.randrange(7), i) for i in range(length)]
            expected = [item for key in range(7) for item in values if item[0] == key]
            for algorithm in (git.merge_sort, git.insertion_sort):
                self.assertEqual(algorithm(values, key=lambda item: item[0]), expected)
            self.assertEqual([item[1] for item in values], list(range(length)))

    def test_diff_reconstructs_both_inputs_with_minimal_edit_count(self):
        rng = random.Random(7)
        for _ in range(60):
            a = rng.choices(["a", "b", "c", ""], k=rng.randrange(10))
            b = rng.choices(["a", "b", "c", ""], k=rng.randrange(10))

            @lru_cache(None)
            def count_edits(i, j):
                if i == len(a) or j == len(b):
                    return len(a) - i + len(b) - j
                if a[i] == b[j]:
                    return count_edits(i + 1, j + 1)
                return 1 + min(count_edits(i + 1, j), count_edits(i, j + 1))

            diff = list(git.diff_lines(a, b))
            self.assertEqual([line for sign, line in diff if sign != "+"], a)
            self.assertEqual([line for sign, line in diff if sign != "-"], b)
            self.assertEqual(sum(sign != " " for sign, _ in diff), count_edits(0, 0))

    def test_diff_cli_and_benchmark(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            (base / "before file.txt").write_bytes(b"\xef\xbb\xbfkeep\r\nold\r\nlast")
            (base / "after file.txt").write_bytes(b"keep\nnew\nlast\n")
            (base / "binary.txt").write_bytes(b"\xff")
            output = cli([
                'diff "./before file.txt" "./after file.txt"',
                'diff missing.txt "after file.txt"', 'diff binary.txt "after file.txt"',
                'benchmark 8 16 32', 'exit',
            ], cwd=base)
        self.assertIn("  keep\n- old\n+ new\n  last\n", output)
        self.assertIn("Cannot read file: missing.txt", output)
        self.assertIn("Cannot read file: binary.txt", output)
        self.assertIn("Median of 5 runs per sort", output)
        self.assertEqual(re.findall(r"^\s+(\d+)\s+\d+\.\d{3}\s+\d+\.\d{3}$", output, re.M),
                         ["8", "16", "32"])

    def test_python_310_syntax_and_sort_restriction(self):
        # 분리한 모듈도 같은 파이썬 버전과 직접 정렬 구현 조건을 지켜야 한다.
        sources = [entry, *(entry.parent / "mini_git").rglob("*.py")]
        for path in sources:
            with self.subTest(source=path.name):
                tree = ast.parse(path.read_text(encoding="utf-8"), feature_version=(3, 10))
                for node in ast.walk(tree):
                    if not isinstance(node, ast.Call):
                        continue
                    func = node.func
                    if isinstance(func, ast.Name):
                        self.assertNotEqual(func.id, "sorted")
                    if isinstance(func, ast.Attribute):
                        self.assertNotEqual(func.attr, "sort")


if __name__ == "__main__":
    unittest.main(verbosity=2)
