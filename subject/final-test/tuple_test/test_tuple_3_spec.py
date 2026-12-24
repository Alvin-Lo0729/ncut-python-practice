"""
元組 額外練習 3. 數字搜尋：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/tuple_test/test_tuple_3_spec.py -v
    pytest subject/final-test/tuple_test/test_tuple_3_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 tuple_3.py，把兩行輸入餵給 input()，再比對 print 出來的每一行。
  兩個提示文字「請輸入數字：」「要找的數字：」會先被拿掉再比對。
"""
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("tuple_3.py")
PROMPTS = ["請輸入數字：", "要找的數字："]


def run(nums, key):
    """執行 tuple_3.py，依序輸入數字和要找的數，回傳去掉提示文字後的輸出。"""
    result = subprocess.run(
        [sys.executable, str(PROGRAM)],
        input=f"{nums}\n{key}\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    out = result.stdout
    for prompt in PROMPTS:
        out = out.replace(prompt, "")
    return out.splitlines()


# 每組：(數字, 要找的數, 第 1 行, 第 2 行)
CASES = {
    # 範例
    "example": ("3 5 3 8 3", "3",
                "共 5 個數字，反轉後：(3, 8, 3, 5, 3)",
                "3 出現 3 次，第一次在索引 0"),
    # 找不到：不能直接呼叫 index()，否則 ValueError
    "not_found": ("1 2 3", "9",
                  "共 3 個數字，反轉後：(3, 2, 1)",
                  "找不到 9"),
    # 只有一個數字：單一元素的 tuple 要印成 (7,)，有逗號
    "single": ("7", "7",
               "共 1 個數字，反轉後：(7,)",
               "7 出現 1 次，第一次在索引 0"),
    # 第一次出現不在開頭：index 是「索引」，從 0 起算
    "not_at_start": ("4 6 8 6", "6",
                     "共 4 個數字，反轉後：(6, 8, 6, 4)",
                     "6 出現 2 次，第一次在索引 1"),
    # 負數
    "negative": ("-1 2 -1", "-1",
                 "共 3 個數字，反轉後：(-1, 2, -1)",
                 "-1 出現 2 次，第一次在索引 0"),
    # 找 1 不能找到 10：要轉成 int 比對，不是比字串
    "one_vs_ten": ("10 1 10", "1",
                   "共 3 個數字，反轉後：(10, 1, 10)",
                   "1 出現 1 次，第一次在索引 1"),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


class TestPrompt:
    def test_prompt_text(self):
        result = subprocess.run(
            [sys.executable, str(PROGRAM)], input="1 2\n1\n",
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        assert result.stdout.startswith(PROMPTS[0] + PROMPTS[1]), \
            "兩次 input() 的提示文字要是「請輸入數字：」和「要找的數字：」"


class TestSummary:
    """第 1 行：共幾個數字，以及反轉後的 tuple（小括號）。"""

    @params
    def test_count_and_reversed(self, case):
        nums, key, line1, _ = case
        assert line1 in run(nums, key)


class TestSearch:
    """第 2 行：找得到印次數和第一次的索引；找不到印「找不到 X」。"""

    @params
    def test_search_result(self, case):
        nums, key, _, line2 = case
        assert line2 in run(nums, key)


class TestWholeOutput:
    """兩行都要對，而且順序正確、沒有多印其他東西。"""

    @params
    def test_exact_output(self, case):
        nums, key, line1, line2 = case
        assert run(nums, key) == [line1, line2]
