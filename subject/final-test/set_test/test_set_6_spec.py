"""
集合 額外練習 1. 樂透對獎：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/set_test/test_set_6_spec.py -v
    pytest subject/final-test/set_test/test_set_6_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 set_6.py，把兩行號碼依序餵給 input()，再比對 print 出來的每一行。
  兩個提示文字「你的號碼：」「開獎號碼：」會先被拿掉再比對。

  輸出有兩種情況：
    自選號碼有重複：只印一行「號碼重複，請重新輸入」（逗號是全形）
    沒有重複：印兩行
      第 1 行：中 N 個（N 前後各一個空格）
      第 2 行：中獎號碼：…（由小到大，一個空格分隔；沒中印「無」）

  注意：由小到大是照「數字大小」，8 要排在 22 前面！
"""
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("set_6.py")
PROMPTS = ["你的號碼：", "開獎號碼："]
REPEATED = "號碼重複，請重新輸入"


def run(mine, draw):
    """執行 set_6.py，依序輸入兩行號碼，回傳去掉提示文字後的輸出（一行一個元素）。"""
    result = subprocess.run(
        [sys.executable, str(PROGRAM)],
        input=f"{mine}\n{draw}\n",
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


# 每組：(自選號碼, 開獎號碼, 應該印出的 2 行)
CASES = {
    # 範例：8 要排在 22 前面（用字串排序會變成 22 31 8）
    "example": ("3 8 15 22 31 40", "8 9 22 31 33 41",
                ["中 3 個", "中獎號碼：8 22 31"]),
    # 一個都沒中
    "no_match": ("1 2 3 4 5 6", "7 8 9 10 11 12",
                 ["中 0 個", "中獎號碼：無"]),
    # 全中，而且兩行的順序不同；一位數和兩位數混在一起
    "all_match": ("40 5 12 3 21 10", "10 21 3 40 12 5",
                  ["中 6 個", "中獎號碼：3 5 10 12 21 40"]),
    # 只中一個
    "one_match": ("1 2 3 4 5 6", "6 17 28 39 40 41",
                  ["中 1 個", "中獎號碼：6"]),
    # 號碼要整個相同：1 和 11、2 和 22 不算中
    "whole_number_only": ("1 2 3 4 5 6", "11 22 33 44 45 46",
                          ["中 0 個", "中獎號碼：無"]),
}
params = pytest.mark.parametrize("mine, draw, expected", CASES.values(), ids=CASES.keys())


def line(out, number):
    """拿第 number 行（從 1 開始數）；行數不夠時給看得懂的失敗訊息。"""
    assert len(out) >= number, f"應該要有第 {number} 行，但程式只印了 {len(out)} 行：{out}"
    return out[number - 1]


class TestPrompt:
    def test_prompt_text(self):
        result = subprocess.run(
            [sys.executable, str(PROGRAM)], input="1 2 3\n3 4 5\n",
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        assert result.stdout.startswith(PROMPTS[0] + PROMPTS[1]), \
            "兩次 input() 的提示文字要是「你的號碼：」和「開獎號碼：」"


class TestCount:
    """第 1 行：中了幾個。"""

    @params
    def test_count(self, mine, draw, expected):
        assert line(run(mine, draw), 1) == expected[0]


class TestNumbers:
    """第 2 行：中獎號碼，依數字由小到大。"""

    @params
    def test_numbers(self, mine, draw, expected):
        assert line(run(mine, draw), 2) == expected[1]


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, mine, draw, expected):
        assert run(mine, draw) == expected


class TestRepeated:
    """自選號碼有重複：只印「號碼重複，請重新輸入」，不能再印中獎結果。"""

    def test_repeated_and_would_win(self):
        # 8 重複了，就算 8 有開出來也不對獎
        assert run("3 8 8 22 31 40", "8 9 22 31 33 41") == [REPEATED]

    def test_repeated_not_adjacent(self):
        # 重複的號碼沒有相鄰
        assert run("7 1 2 3 4 7", "10 11 12 13 14 15") == [REPEATED]

    def test_all_the_same(self):
        assert run("5 5 5 5 5 5", "1 2 3 4 5 6") == [REPEATED]

    def test_repeated_with_shorter_draw(self):
        # 自選 4 個（去重後剩 3 個），開獎剛好也是 3 個：還是要抓到重複
        assert run("3 8 8 22", "8 9 22") == [REPEATED]

    def test_different_length_is_not_repeated(self):
        # 自選 6 個、開獎 7 個（多一個特別號）：個數不同不代表號碼重複
        assert run("3 8 15 22 31 40", "8 9 22 31 33 41 45") == [
            "中 3 個", "中獎號碼：8 22 31"]
