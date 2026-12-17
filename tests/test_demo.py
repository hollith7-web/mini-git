"""문항별 시연의 범위와 기존 CLI 출력 모드를 확인한다."""

import re
import subprocess
import sys
import unittest
from pathlib import Path


def demo(*args, stdin=""):
    script = Path(__file__).resolve().parents[1] / "demo.py"
    return subprocess.run(
        [sys.executable, str(script), *args], input=stdin, capture_output=True,
        encoding="utf-8", check=True, timeout=60,
    ).stdout


class TestDemo(unittest.TestCase):
    def test_review_covers_each_question_once(self):
        output = demo("review")
        expected = [f"{part}-{n}" for part, size in enumerate((6, 5, 5, 4, 3), 1)
                    for n in range(1, size + 1)]
        self.assertEqual(re.findall(r"^=== (\d-\d) ", output, re.M), expected)
        sections = output.split("=== ")[1:]
        for section in sections:
            self.assertIn("mini-git> ", section)
            self.assertTrue(section.rstrip().endswith("mini-git> quit"))
        self.assertNotIn("변경 후 예상", output)
        self.assertNotIn("제안 코드 실행", output)
        self.assertEqual(output.count("mini-git> quit"), 24)

    def test_search_shows_real_messages_and_hashes(self):
        output = demo("2-3")
        self.assertIn("mini-git> search login\nNo matches", output)
        phrase = output.split('mini-git> search "login feature"')[1].split("mini-git>")[0]
        self.assertIn("commit 00000001 (Ada Lee,", phrase)
        self.assertIn("Login login feature", phrase)
        self.assertNotIn("00000002", phrase)

    def test_explanations_are_separate(self):
        output = demo("review", "--explain")
        self.assertIn("HEAD=feature(2)", output)
        self.assertIn("대기 [3, 5]", output)
        self.assertIn("변경 후 예상", output)
        self.assertIn("제안 코드 실행 1(Alice Kim) → 3(Ada Lee) → 2(Bora Park) → 4(Ada Lee)", output)
        self.assertIn("현재 작성자순 3(Ada Lee) → 4(Ada Lee) → 1(Alice Kim) → 2(Bora Park)", output)
        self.assertIn("Median of 5 runs", output)
        # 같은 한 칸 경로에서도 현재 구현은 연결된 정점 전체의 이웃을 읽는다.
        scale = output.split("=== 4-1 ")[1].split("=== 4-2 ")[0]
        rows = [line.split() for line in scale.splitlines() if line.strip()[:1].isdigit()]
        self.assertEqual(rows, [
            ["100", "1", "100", "100", "1", "100"],
            ["1000", "1", "1000", "1000", "1", "1000"],
        ])

    def test_raw_mode_keeps_cli_transcript(self):
        output = demo("1-4", "--raw")
        self.assertIn("Path: 00000001 -> 00000002 -> 00000004", output)
        self.assertIn("No path", output)
        self.assertIn("Unknown commit: deadbeef", output)
        self.assertIn("mini-git> quit", output)

    def test_step_and_quit(self):
        output = demo("review", "--step", stdin="\nq\n")
        self.assertIn("=== 1-2 ", output)
        self.assertNotIn("=== 1-3 ", output)
