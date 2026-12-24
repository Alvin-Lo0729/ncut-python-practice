"""
元組 額外練習 2. 成績紀錄：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/tuple_test/test_tuple_2_spec.py -v
    pytest subject/final-test/tuple_test/test_tuple_2_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 tuple_2.py，比對 print 出來的每一行。

  除了題目給的資料，測試還會偷偷把你程式裡 `students = (...)` 那一行
  換成別的學生資料再執行，檢查你的程式不是「看著答案寫死」。
  所以請保留 `students = ...` 這個變數名稱。

  TestUsesUnpacking 會讀你的程式碼，檢查 for 迴圈有沒有用
  `for name, score in students` 這種解包寫法（題目規定）。
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("tuple_2.py")


def run(students=None):
    """執行 tuple_2.py 並回傳輸出。給 students 時，先把 students = (...) 換掉。"""
    source = PROGRAM.read_text(encoding="utf-8")
    if students is not None:
        tree = ast.parse(source)
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "students" for t in node.targets
            ):
                node.value = ast.parse(repr(students), mode="eval").body
                break
        else:
            pytest.fail("程式裡找不到 students = (...) 這一行，請保留變數名稱 students")
        source = ast.unparse(tree)
    result = subprocess.run(
        [sys.executable, "-c", source],
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout.splitlines()


# 每組：(學生資料, 及格名單, 不及格人數, 最高分)
CASES = {
    # 題目原本的資料；Dan 剛好 60 分算及格
    "original": (None, "Amy Cat Dan", 1, "Cat 92"),
    # 最高分在第一位：抓「最高分」的起始值設錯
    "best_first": ((("Zoe", 99), ("Amy", 70), ("Ben", 40)), "Zoe Amy", 1, "Zoe 99"),
    # 最高分同分：取先出現的 Amy，不是後面的 Ben
    "tie": ((("Amy", 92), ("Ben", 92), ("Cat", 50)), "Amy Ben", 1, "Amy 92"),
    # 全部及格：不及格人數 0；最高分在最後一位
    "all_pass": ((("Amy", 60), ("Ben", 100)), "Amy Ben", 0, "Ben 100"),
    # 59 分不及格、61 分及格
    "boundary": ((("Amy", 61), ("Ben", 59), ("Cat", 95), ("Dan", 30)), "Amy Cat", 2, "Cat 95"),
    # 全部不及格：及格名單是空的，但最高分還是要找得到
    "all_fail": ((("Amy", 50), ("Ben", 30)), "", 2, "Amy 50"),
    # 全部 0 分：「目前最高」的起始值如果是 '' 和 0，會印出沒有名字的「 0」
    "all_zero": ((("Amy", 0), ("Ben", 0)), "", 2, "Amy 0"),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


class TestPassed:
    """第 1 行：及格名單（≥ 60），依原順序，名字用空白隔開。"""

    @params
    def test_passed(self, case):
        students, passed, _, _ = case
        assert f"及格：{passed}" in run(students)


class TestFailCount:
    """第 2 行：不及格人數（< 60）。"""

    @params
    def test_fail_count(self, case):
        students, _, fail, _ = case
        assert f"不及格人數：{fail}" in run(students)


class TestBest:
    """第 3 行：最高分的學生，「名字 分數」，同分取先出現的。"""

    @params
    def test_best(self, case):
        students, _, _, best = case
        assert f"最高分：{best}" in run(students)


class TestWholeOutput:
    """三行都要對，而且順序正確、沒有多印其他東西。"""

    @params
    def test_exact_output(self, case):
        students, passed, fail, best = case
        assert run(students) == [
            f"及格：{passed}",
            f"不及格人數：{fail}",
            f"最高分：{best}",
        ]


class TestUsesUnpacking:
    """題目規定用 for name, score in students 解包走訪。"""

    def test_for_loop_unpacks_tuple(self):
        tree = ast.parse(PROGRAM.read_text(encoding="utf-8"))
        used = any(
            isinstance(node, ast.For) and isinstance(node.target, ast.Tuple)
            for node in ast.walk(tree)
        )
        assert used, "題目要求 for 迴圈直接解包，例如 for name, score in students:"
