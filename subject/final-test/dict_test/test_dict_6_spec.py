"""
字典 額外練習 1. 單字計數：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/dict_test/test_dict_6_spec.py -v
    pytest subject/final-test/dict_test/test_dict_6_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 dict_6.py，把一行句子餵給 input()，再比對 print 出來的每一行。
  提示文字「請輸入句子：」會先被拿掉再比對。

  輸出分成兩部分：
    前面幾行：每個單字的次數「單字: 次數」，依「字母順序」（半形冒號，後面一個空格）
    最後一行：「最常出現：單字（N 次）」，平手取句子裡「先出現」的（全形冒號、括號）

  注意：印次數是照字母順序，但平手時取的是句子裡先出現的，兩個順序不一樣！
"""
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("dict_6.py")
PROMPT = "請輸入句子："


def run(text):
    """執行 dict_6.py，輸入 text，回傳去掉提示文字後的輸出（一行一個元素）。"""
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


# 每組：(輸入, 每個單字的次數那幾行, 最後一行)
CASES = {
    # 範例：THE、the 算同一個字
    "example": ("the cat and the dog and THE bird",
                ["and: 2", "bird: 1", "cat: 1", "dog: 1", "the: 3"],
                "最常出現：the（3 次）"),
    # 平手：a、b 都 2 次。印的時候 a 在前（字母順序），
    # 但最常出現要取句子裡先出現的 b，不是字母排前面的 a
    "tie_first_seen_not_abc": ("b a b a",
                               ["a: 2", "b: 2"],
                               "最常出現：b（2 次）"),
    # 平手，而且 y 比 x 先「數到」2 次：還是要取句子裡先出現的 x
    "tie_reached_later": ("x y y x",
                          ["x: 2", "y: 2"],
                          "最常出現：x（2 次）"),
    # 大小寫混在一起：全部變小寫後算同一個字，印出來也是小寫
    "mixed_case": ("Hi hi HI",
                   ["hi: 3"],
                   "最常出現：hi（3 次）"),
    # 只有一個字
    "single_word": ("Python",
                    ["python: 1"],
                    "最常出現：python（1 次）"),
    # 好幾個空白：split() 會自動處理，不會切出空字串
    "many_spaces": ("a  b   a",
                    ["a: 2", "b: 1"],
                    "最常出現：a（2 次）"),
    # 字母順序：apple 要排在 zoo 前面，不是照出現順序
    "abc_order": ("zoo apple zoo",
                  ["apple: 1", "zoo: 2"],
                  "最常出現：zoo（2 次）"),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


class TestPrompt:
    def test_prompt_text(self):
        result = subprocess.run(
            [sys.executable, str(PROGRAM)], input="a\n",
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        assert result.stdout.startswith(PROMPT), "input() 的提示文字要是「請輸入句子：」"


class TestCounts:
    """前面幾行：每個單字的次數，依字母順序，全部小寫。"""

    @params
    def test_word_counts(self, case):
        text, counts, _ = case
        assert run(text)[:-1] == counts


class TestMost:
    """最後一行：最常出現的單字，平手取句子裡先出現的。"""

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
