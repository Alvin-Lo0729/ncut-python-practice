"""
集合 實作題 2. 兩班選修比較：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/set_test/test_set_2_spec.py -v
    pytest subject/final-test/set_test/test_set_2_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 set_2.py，把兩行科目依序餵給 input()，再比對 print 出來的每一行。
  兩個提示文字「A班選修：」「B班選修：」會先被拿掉再比對。

  輸出固定 4 行（冒號、括號都是全形，科目之間一個空格，依字母順序）：
    第 1 行：兩班都有選：…
    第 2 行：只有A班選：…
    第 3 行：只有B班選：…
    第 4 行：全部科目（共N科）：…
  前 3 行如果沒有科目，冒號後面印「無」。
"""
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("set_2.py")
PROMPTS = ["A班選修：", "B班選修："]


def run(a, b):
    """執行 set_2.py，依序輸入兩班科目，回傳去掉提示文字後的輸出（一行一個元素）。"""
    result = subprocess.run(
        [sys.executable, str(PROGRAM)],
        input=f"{a}\n{b}\n",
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


# 每組：(A班輸入, B班輸入, 應該印出的 4 行)
CASES = {
    # 範例：A 班的 AI 輸入了兩次，只能算一科
    "example": ("AI Web DB AI", "DB IoT Game Web",
                ["兩班都有選：DB Web", "只有A班選：AI", "只有B班選：Game IoT",
                 "全部科目（共5科）：AI DB Game IoT Web"]),
    # 完全沒有共同科目：第 1 行印「無」
    "nothing_in_common": ("Web AI", "Game DB",
                          ["兩班都有選：無", "只有A班選：AI Web", "只有B班選：DB Game",
                           "全部科目（共4科）：AI DB Game Web"]),
    # 兩班選的一樣（順序不同）：第 2、3 行都印「無」
    "same_subjects": ("Web AI DB", "DB Web AI",
                      ["兩班都有選：AI DB Web", "只有A班選：無", "只有B班選：無",
                       "全部科目（共3科）：AI DB Web"]),
    # A 班的科目 B 班全都有：只有第 2 行印「無」
    "a_inside_b": ("DB AI", "Web DB AI",
                   ["兩班都有選：AI DB", "只有A班選：無", "只有B班選：Web",
                    "全部科目（共3科）：AI DB Web"]),
    # 反過來，B 班的科目 A 班全都有：只有第 3 行印「無」
    "b_inside_a": ("Web DB AI", "DB",
                   ["兩班都有選：DB", "只有A班選：AI Web", "只有B班選：無",
                    "全部科目（共3科）：AI DB Web"]),
    # 兩班各自都有重複輸入：總科數不能多算
    "repeats_in_both": ("AI AI DB DB", "DB DB Web Web",
                        ["兩班都有選：DB", "只有A班選：AI", "只有B班選：Web",
                         "全部科目（共3科）：AI DB Web"]),
    # B 班沒人選（直接按 Enter）
    "b_empty": ("DB AI", "",
                ["兩班都有選：無", "只有A班選：AI DB", "只有B班選：無",
                 "全部科目（共2科）：AI DB"]),
}
params = pytest.mark.parametrize("a, b, expected", CASES.values(), ids=CASES.keys())


def line(out, number):
    """拿第 number 行（從 1 開始數）；行數不夠時給看得懂的失敗訊息。"""
    assert len(out) >= number, f"應該要有第 {number} 行，但程式只印了 {len(out)} 行：{out}"
    return out[number - 1]


class TestPrompt:
    def test_prompt_text(self):
        result = subprocess.run(
            [sys.executable, str(PROGRAM)], input="AI\nDB\n",
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        assert result.stdout.startswith(PROMPTS[0] + PROMPTS[1]), \
            "兩次 input() 的提示文字要是「A班選修：」和「B班選修：」"


class TestBoth:
    """第 1 行：兩班都有選的科目。"""

    @params
    def test_both(self, a, b, expected):
        assert line(run(a, b), 1) == expected[0]


class TestOnlyOneClass:
    """第 2、3 行：只有其中一班選的科目。"""

    @params
    def test_only_a(self, a, b, expected):
        assert line(run(a, b), 2) == expected[1]

    @params
    def test_only_b(self, a, b, expected):
        assert line(run(a, b), 3) == expected[2]


class TestAll:
    """第 4 行：全部科目與科數。"""

    @params
    def test_all(self, a, b, expected):
        assert line(run(a, b), 4) == expected[3]


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, a, b, expected):
        assert run(a, b) == expected
