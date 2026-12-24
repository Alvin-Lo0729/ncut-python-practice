"""
集合 實作題 1. 名單去重：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/set_test/test_set_1_spec.py -v
    pytest subject/final-test/set_test/test_set_1_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 set_1.py，把一行名單餵給 input()，再比對 print 出來的每一行。
  提示文字「請輸入報名名單：」會先被拿掉再比對。

  輸出固定 4 行（冒號都是全形「：」，名字之間一個空格）：
    第 1 行：原始筆數：N
    第 2 行：不重複人數：N
    第 3 行：排序名單：…（依字母順序）
    第 4 行：重複報名：…（依字母順序）；沒有人重複就印「沒有重複報名」

  注意：集合沒有固定順序，直接印出來每次執行的順序可能不同！
"""
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("set_1.py")
PROMPT = "請輸入報名名單："


def run(text):
    """執行 set_1.py，輸入 text，回傳去掉提示文字後的輸出（一行一個元素）。"""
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


# 每組：(輸入, 應該印出的 4 行)
CASES = {
    # 範例
    "example": ("Amy Bob Amy Cindy Bob David",
                ["原始筆數：6", "不重複人數：4",
                 "排序名單：Amy Bob Cindy David", "重複報名：Amy Bob"]),
    # 沒有人重複：第 4 行整行換成另一句話
    "no_duplicate": ("Cindy Amy Bob",
                     ["原始筆數：3", "不重複人數：3",
                      "排序名單：Amy Bob Cindy", "沒有重複報名"]),
    # 同一個人報名 3 次：重複名單裡只能出現一次
    "three_times": ("Amy Amy Amy Bob",
                    ["原始筆數：4", "不重複人數：2",
                     "排序名單：Amy Bob", "重複報名：Amy"]),
    # 重複的名字也要依字母排序，不是照出現順序
    "duplicates_sorted": ("Zoe Eva Bob Zoe Eva Bob Amy",
                          ["原始筆數：7", "不重複人數：4",
                           "排序名單：Amy Bob Eva Zoe", "重複報名：Bob Eva Zoe"]),
    # 只有一個人
    "single_name": ("Amy",
                    ["原始筆數：1", "不重複人數：1",
                     "排序名單：Amy", "沒有重複報名"]),
    # 好幾個空白：不能切出空字串，否則筆數會多算
    "many_spaces": ("Bob  Amy   Bob",
                    ["原始筆數：3", "不重複人數：2",
                     "排序名單：Amy Bob", "重複報名：Bob"]),
}
params = pytest.mark.parametrize("text, expected", CASES.values(), ids=CASES.keys())


def line(out, number):
    """拿第 number 行（從 1 開始數）；行數不夠時給看得懂的失敗訊息。"""
    assert len(out) >= number, f"應該要有第 {number} 行，但程式只印了 {len(out)} 行：{out}"
    return out[number - 1]


class TestPrompt:
    def test_prompt_text(self):
        result = subprocess.run(
            [sys.executable, str(PROGRAM)], input="Amy\n",
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        assert result.stdout.startswith(PROMPT), "input() 的提示文字要是「請輸入報名名單：」"


class TestCounts:
    """第 1、2 行：原始筆數與不重複人數。"""

    @params
    def test_total(self, text, expected):
        assert line(run(text), 1) == expected[0]

    @params
    def test_unique(self, text, expected):
        assert line(run(text), 2) == expected[1]


class TestSortedNames:
    """第 3 行：不重複的名單，依字母排序。"""

    @params
    def test_sorted_names(self, text, expected):
        assert line(run(text), 3) == expected[2]


class TestDuplicates:
    """第 4 行：重複報名的名字，或「沒有重複報名」。"""

    @params
    def test_duplicates(self, text, expected):
        assert line(run(text), 4) == expected[3]


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, text, expected):
        assert run(text) == expected
