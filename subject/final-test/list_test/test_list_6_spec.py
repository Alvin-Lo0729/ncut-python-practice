"""
串列 額外練習 1. 成績排名：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/list_test/test_list_6_spec.py -v
    pytest subject/final-test/list_test/test_list_6_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 list_6.py，把成績當成鍵盤輸入餵給 input()，
  再比對 print 出來的每一行。所以你照上機考的寫法寫就好，不用包成函式。
  提示文字「請輸入成績：」會先被拿掉再比對。
"""
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("list_6.py")
PROMPT = "請輸入成績："


def run(text):
    """執行 list_6.py，輸入 text，回傳去掉提示文字後的輸出（一行一個元素）。"""
    result = subprocess.run(
        [sys.executable, str(PROGRAM)],
        input=text + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout.replace(PROMPT, "").splitlines()


# 每組：(輸入, 由高到低, 前三名, 平均, 原本的順序)
CASES = {
    # 範例
    "example": ("85 72 58 95 81", "[95, 85, 81, 72, 58]", "[95, 85, 81]", "79.3", "[85, 72, 58, 95, 81]"),
    # 有同分；平均剛好是整數也要印成 80.0
    "tie": ("90 90 60 70", "[90, 90, 70, 60]", "[90, 90, 70]", "80.0", "[90, 90, 60, 70]"),
    # 輸入已經由小到大
    "ascending": ("1 2 3 4 5", "[5, 4, 3, 2, 1]", "[5, 4, 3]", "3.0", "[1, 2, 3, 4, 5]"),
    # 剛好三個，去頭去尾只剩一個
    "three": ("50 100 70", "[100, 70, 50]", "[100, 70, 50]", "70.0", "[50, 100, 70]"),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


class TestPrompt:
    def test_prompt_text(self):
        result = subprocess.run(
            [sys.executable, str(PROGRAM)], input="1 2 3\n",
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        assert result.stdout.startswith(PROMPT), "input() 的提示文字要是「請輸入成績：」"


class TestRanked:
    """第 1 行：由高到低。"""

    @params
    def test_sorted_high_to_low(self, case):
        text, ranked, *_ = case
        assert f"由高到低：{ranked}" in run(text)

    def test_scores_are_int_not_str(self):
        # 如果忘了 int()，會印出 ['9', '10', '8']，而且字串排序 '9' > '10'
        assert "由高到低：[10, 9, 8]" in run("9 10 8")


class TestTop3:
    """第 2 行：前三名。"""

    @params
    def test_top_three(self, case):
        text, _, top3, *_ = case
        assert f"前三名：{top3}" in run(text)


class TestTrimmedAverage:
    """第 3 行：去掉最高與最低後的平均，小數 1 位。"""

    @params
    def test_trimmed_average(self, case):
        text, _, _, avg, _ = case
        assert f"去掉最高最低後平均：{avg}" in run(text)


class TestOriginalUnchanged:
    """第 4 行：原本的 list 順序沒變（用 sort() 會被改掉）。"""

    @params
    def test_original_order_kept(self, case):
        text, *_, original = case
        assert f"原本的順序沒變：{original}" in run(text)


class TestWholeOutput:
    """四行都要對，而且順序要正確、沒有多印其他東西。"""

    @params
    def test_exact_output(self, case):
        text, ranked, top3, avg, original = case
        assert run(text) == [
            f"由高到低：{ranked}",
            f"前三名：{top3}",
            f"去掉最高最低後平均：{avg}",
            f"原本的順序沒變：{original}",
        ]
