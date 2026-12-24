"""
元組 額外練習 5. 學生紀錄查詢：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/tuple_test/test_tuple_5_spec.py -v
    pytest subject/final-test/tuple_test/test_tuple_5_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 tuple_5.py，把姓名餵給 input()，再比對 print 出來的每一行。
  提示文字「請輸入姓名：」會先被拿掉再比對。

  TestOtherRecords 會偷偷把你程式裡 `records = (...)` 那一行換成別的資料
  再執行，檢查你的程式不是「看著答案寫死」。所以請保留 `records` 這個變數名稱。

  TestUsesUnpacking 會讀你的程式碼，檢查 for 迴圈有沒有用
  `for n, s in records` 這種解包寫法（題目規定）。
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("tuple_5.py")
PROMPT = "請輸入姓名："


def run(name, records=None):
    """執行 tuple_5.py，輸入 name；給 records 時先把 records = (...) 換掉。"""
    source = PROGRAM.read_text(encoding="utf-8")
    if records is not None:
        tree = ast.parse(source)
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "records" for t in node.targets
            ):
                node.value = ast.parse(repr(records), mode="eval").body
                break
        else:
            pytest.fail("程式裡找不到 records = (...) 這一行，請保留變數名稱 records")
        source = ast.unparse(tree)
    result = subprocess.run(
        [sys.executable, "-c", source],
        input=name + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout.replace(PROMPT, "").splitlines()


class TestPrompt:
    def test_prompt_text(self):
        result = subprocess.run(
            [sys.executable, str(PROGRAM)], input="Amy\n",
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        assert result.stdout.startswith(PROMPT), "input() 的提示文字要是「請輸入姓名：」"


class TestFound:
    """查得到：第 1 行「姓名 共 N 筆：(分數 tuple)」，第 2 行「最高 X，最低 Y」。"""

    def test_amy_two_records(self):
        # 範例：Amy 有兩筆，依原本順序 (80, 70)，不要排序
        assert run("Amy") == ["Amy 共 2 筆：(80, 70)", "最高 80，最低 70"]

    def test_ben_single_record(self):
        # 只有一筆：單一元素的 tuple 要印成 (55,)，有逗號
        assert run("Ben") == ["Ben 共 1 筆：(55,)", "最高 55，最低 55"]

    def test_cat_single_record(self):
        assert run("Cat") == ["Cat 共 1 筆：(92,)", "最高 92，最低 92"]


class TestNotFound:
    """查不到：只印一行「查無此人」。"""

    def test_unknown_name(self):
        assert run("Zoe") == ["查無此人"]

    def test_case_sensitive(self):
        # 大小寫要完全相同，amy 不是 Amy
        assert run("amy") == ["查無此人"]


class TestOtherRecords:
    """換一份紀錄也要算對。"""

    OTHER = (("Amy", 60), ("Bob", 99), ("Amy", 90), ("Amy", 75))

    def test_three_records_keep_order(self):
        # 三筆依原順序；最高、最低不在頭尾
        assert run("Amy", self.OTHER) == ["Amy 共 3 筆：(60, 90, 75)", "最高 90，最低 60"]

    def test_other_single(self):
        assert run("Bob", self.OTHER) == ["Bob 共 1 筆：(99,)", "最高 99，最低 99"]

    def test_other_not_found(self):
        # 原本資料裡有 Ben，換掉之後就查不到了
        assert run("Ben", self.OTHER) == ["查無此人"]


class TestUsesUnpacking:
    """題目規定用 for n, s in records 解包走訪。"""

    def test_for_loop_unpacks_tuple(self):
        tree = ast.parse(PROGRAM.read_text(encoding="utf-8"))
        used = any(
            isinstance(node, ast.For) and isinstance(node.target, ast.Tuple)
            for node in ast.walk(tree)
        )
        assert used, "題目要求 for 迴圈直接解包，例如 for n, s in records:"
