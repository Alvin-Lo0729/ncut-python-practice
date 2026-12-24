"""
集合 實作題 4. 共同字母：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/set_test/test_set_4_spec.py -v
    pytest subject/final-test/set_test/test_set_4_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 set_4.py，把兩個單字依序餵給 input()，再比對 print 出來的每一行。
  兩個提示文字「第1個單字：」「第2個單字：」會先被拿掉再比對。

  輸出固定 4 行（冒號是全形，字母之間一個空格，一律小寫、依字母順序）：
    第 1 行：共同字母：…
    第 2 行：只在第1個：…
    第 3 行：只在第2個：…
    第 4 行：共同字母有 N 個（N 前後各一個空格），或「兩個單字沒有共同字母」
  前 3 行如果沒有字母，冒號後面印「無」。
"""
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("set_4.py")
PROMPTS = ["第1個單字：", "第2個單字："]


def run(w1, w2):
    """執行 set_4.py，依序輸入兩個單字，回傳去掉提示文字後的輸出（一行一個元素）。"""
    result = subprocess.run(
        [sys.executable, str(PROGRAM)],
        input=f"{w1}\n{w2}\n",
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


# 每組：(第1個單字, 第2個單字, 應該印出的 4 行)
CASES = {
    # 範例：Grape 的 G 要變成小寫 g
    "example": ("apple", "Grape",
                ["共同字母：a e p", "只在第1個：l", "只在第2個：g r", "共同字母有 3 個"]),
    # 沒有共同字母：第 1 行印「無」，第 4 行整行換成另一句話
    "nothing_in_common": ("dog", "cat",
                          ["共同字母：無", "只在第1個：d g o", "只在第2個：a c t",
                           "兩個單字沒有共同字母"]),
    # 字母完全一樣（順序不同）：第 2、3 行都印「無」
    "same_letters": ("listen", "silent",
                     ["共同字母：e i l n s t", "只在第1個：無", "只在第2個：無",
                      "共同字母有 6 個"]),
    # 同一個字，只差大小寫：不分大小寫，所以全部都是共同字母
    "only_case_differs": ("PYTHON", "python",
                          ["共同字母：h n o p t y", "只在第1個：無", "只在第2個：無",
                           "共同字母有 6 個"]),
    # 同一個字母出現很多次，只能算一個
    "repeated_letters": ("banana", "Panama",
                         ["共同字母：a n", "只在第1個：b", "只在第2個：m p",
                          "共同字母有 2 個"]),
    # 第 1 個單字的字母，第 2 個全都有：只有第 2 行印「無」
    "first_inside_second": ("Tea", "Steam",
                            ["共同字母：a e t", "只在第1個：無", "只在第2個：m s",
                             "共同字母有 3 個"]),
}
params = pytest.mark.parametrize("w1, w2, expected", CASES.values(), ids=CASES.keys())


def line(out, number):
    """拿第 number 行（從 1 開始數）；行數不夠時給看得懂的失敗訊息。"""
    assert len(out) >= number, f"應該要有第 {number} 行，但程式只印了 {len(out)} 行：{out}"
    return out[number - 1]


class TestPrompt:
    def test_prompt_text(self):
        result = subprocess.run(
            [sys.executable, str(PROGRAM)], input="apple\nGrape\n",
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        assert result.stdout.startswith(PROMPTS[0] + PROMPTS[1]), \
            "兩次 input() 的提示文字要是「第1個單字：」和「第2個單字：」"


class TestCommon:
    """第 1 行：兩個單字都有的字母。"""

    @params
    def test_common(self, w1, w2, expected):
        assert line(run(w1, w2), 1) == expected[0]


class TestOnlyOneWord:
    """第 2、3 行：只在其中一個單字出現的字母。"""

    @params
    def test_only_first(self, w1, w2, expected):
        assert line(run(w1, w2), 2) == expected[1]

    @params
    def test_only_second(self, w1, w2, expected):
        assert line(run(w1, w2), 3) == expected[2]


class TestSummary:
    """第 4 行：共同字母有幾個，或「兩個單字沒有共同字母」。"""

    @params
    def test_summary(self, w1, w2, expected):
        assert line(run(w1, w2), 4) == expected[3]


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, w1, w2, expected):
        assert run(w1, w2) == expected
