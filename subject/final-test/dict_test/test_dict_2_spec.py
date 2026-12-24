"""
字典 實作題 2. 字元出現次數統計：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/dict_test/test_dict_2_spec.py -v
    pytest subject/final-test/dict_test/test_dict_2_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 dict_2.py，把一行英文餵給 input()，再比對 print 出來的每一行。
  提示文字「請輸入一行英文：」會先被拿掉再比對。

  輸出分成兩部分：
    前面幾行：每個字元的次數「字元: 次數」（冒號是半形，後面有一個空格）
    最後一行：「出現最多：字元（N 次）」（冒號、括號都是全形）
"""
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("dict_2.py")
PROMPT = "請輸入一行英文："


def run(text):
    """執行 dict_2.py，輸入 text，回傳去掉提示文字後的輸出（一行一個元素）。"""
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


# 每組：(輸入, 每個字元的次數那幾行, 最後一行)
CASES = {
    # 範例：大小寫不同，H 和 h 分開算；空白不算
    "example": ("Hi hi", ["H: 1", "i: 2", "h: 1"], "出現最多：i（2 次）"),
    # 並列：a、b 都 2 次，取先出現的 a（比較時用 > 不是 >=）
    "tie": ("abab", ["a: 2", "b: 2"], "出現最多：a（2 次）"),
    # 並列，但 b 比 a 先「數到」2 次：還是要取先出現（在句子裡排前面）的 a
    "tie_reached_later": ("abba", ["a: 2", "b: 2"], "出現最多：a（2 次）"),
    # 只有一種字元
    "single_char": ("aaa", ["a: 3"], "出現最多：a（3 次）"),
    # 依第一次出現的順序，不是字母順序（c 在 a 前面）；全部 1 次取第一個
    "first_seen_order": ("cab", ["c: 1", "a: 1", "b: 1"], "出現最多：c（1 次）"),
    # 最多的在最後面
    "max_at_end": ("abcc", ["a: 1", "b: 1", "c: 2"], "出現最多：c（2 次）"),
    # 數字和符號也是字元，要一起算
    "symbols": ("x1!x", ["x: 2", "1: 1", "!: 1"], "出現最多：x（2 次）"),
    # 連續好幾個空白，一個都不能算進去
    "many_spaces": ("a  b   a", ["a: 2", "b: 1"], "出現最多：a（2 次）"),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


class TestPrompt:
    def test_prompt_text(self):
        result = subprocess.run(
            [sys.executable, str(PROGRAM)], input="a\n",
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        assert result.stdout.startswith(PROMPT), "input() 的提示文字要是「請輸入一行英文：」"


class TestCounts:
    """前面幾行：每個字元的次數，依第一次出現的順序，空白不算。"""

    @params
    def test_char_counts(self, case):
        text, counts, _ = case
        assert run(text)[:-1] == counts


class TestMost:
    """最後一行：出現最多的字元，並列取先出現的。"""

    @params
    def test_most_common(self, case):
        text, _, most = case
        out = run(text)
        assert out, "沒有任何輸出"
        assert out[-1] == most


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, case):
        text, counts, most = case
        assert run(text) == counts + [most]
