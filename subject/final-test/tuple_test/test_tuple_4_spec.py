"""
元組 額外練習 4. 座標去重（tuple＋集合）：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/tuple_test/test_tuple_4_spec.py -v
    pytest subject/final-test/tuple_test/test_tuple_4_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 tuple_4.py，把每一行座標（最後是 end）餵給 input()，
  再比對 print 出來的每一行。每次的提示文字「輸入座標(x y)：」會先被拿掉再比對。

  TestUsesSet 會讀你的程式碼，檢查有沒有用 set（題目規定放進集合）。
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("tuple_4.py")
PROMPT = "輸入座標(x y)："


def run(lines):
    """執行 tuple_4.py，依序輸入每一行，回傳去掉提示文字後的輸出。"""
    result = subprocess.run(
        [sys.executable, str(PROGRAM)],
        input="\n".join(lines) + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout.replace(PROMPT, "").splitlines()


# 每組：(輸入的每一行, 預期輸出)
CASES = {
    # 範例
    "example": (["1 2", "0 0", "1 2", "3 1", "end"],
                ["共輸入 4 個，不重複 3 個", "(0, 0)", "(1, 2)", "(3, 1)"]),
    # 一開始就輸入 end：一個都沒有，只印統計
    "empty": (["end"],
              ["共輸入 0 個，不重複 0 個"]),
    # 同一個點輸入三次：集合只留一份
    "all_same": (["5 5", "5 5", "5 5", "end"],
                 ["共輸入 3 個，不重複 1 個", "(5, 5)"]),
    # (1, 2) 和 (2, 1) 是不同的點：tuple 有順序
    "order_matters": (["1 2", "2 1", "end"],
                      ["共輸入 2 個，不重複 2 個", "(1, 2)", "(2, 1)"]),
    # 有負數和兩位數：要轉成 int 才會照數字大小排（字串會把 "10" 排在 "2" 前面）
    "numeric_sort": (["10 0", "-1 3", "2 0", "end"],
                     ["共輸入 3 個，不重複 3 個", "(-1, 3)", "(2, 0)", "(10, 0)"]),
    # x 一樣時再比 y
    "sort_by_y": (["1 5", "1 2", "0 9", "end"],
                  ["共輸入 3 個，不重複 3 個", "(0, 9)", "(1, 2)", "(1, 5)"]),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


class TestPrompt:
    def test_prompt_text(self):
        result = subprocess.run(
            [sys.executable, str(PROGRAM)], input="1 2\nend\n",
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        assert result.stdout.startswith(PROMPT + PROMPT), \
            "每次 input() 的提示文字都要是「輸入座標(x y)：」"


class TestSummary:
    """第 1 行：共輸入幾個（含重複），不重複幾個。"""

    @params
    def test_summary_line(self, case):
        lines, expected = case
        out = run(lines)
        assert out, "沒有任何輸出"
        assert out[0] == expected[0]


class TestPoints:
    """第 2 行之後：不重複的座標，由小到大，每行一個，格式 (x, y)。"""

    @params
    def test_sorted_unique_points(self, case):
        lines, expected = case
        assert run(lines)[1:] == expected[1:]


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, case):
        lines, expected = case
        assert run(lines) == expected


class TestUsesSet:
    """題目規定把座標 tuple 放進集合 set。"""

    def test_uses_set(self):
        tree = ast.parse(PROGRAM.read_text(encoding="utf-8"))
        used = any(
            (isinstance(node, ast.Name) and node.id == "set")
            or isinstance(node, (ast.Set, ast.SetComp))
            for node in ast.walk(tree)
        )
        assert used, "題目要求把座標放進集合，例如 points = set()"
