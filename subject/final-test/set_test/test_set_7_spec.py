"""
集合 額外練習 2. 母音檢查：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/set_test/test_set_7_spec.py -v
    pytest subject/final-test/set_test/test_set_7_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 set_7.py，把一行英文餵給 input()，再比對 print 出來的每一行。
  提示文字「請輸入一行英文：」會先被拿掉再比對。

  輸出固定 2 行（冒號都是全形「：」，母音之間一個空格）：
    第 1 行：用到的母音：…（小寫，依字母順序）
    第 2 行：沒用到：…（小寫，依字母順序）；五個都有就整行改印「五個母音全都有」

  題目沒有規定「一個母音都沒用到」要印什麼，所以不測。
"""
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("set_7.py")
PROMPT = "請輸入一行英文："


def execute(text):
    """執行 set_7.py，輸入 text，回傳完整輸出（包含提示文字）。"""
    result = subprocess.run(
        [sys.executable, "-X", "utf8", str(PROGRAM)],
        input=text + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


def run(text):
    """回傳去掉提示文字後的輸出（一行一個元素）。"""
    return execute(text).replace(PROMPT, "").splitlines()


# 每組：(輸入, 應該印出的 2 行)
CASES = {
    # 範例
    "example": ("Hello World", ["用到的母音：e o", "沒用到：a i u"]),
    # 全部大寫：也要算，而且印出來是小寫
    "upper_case": ("APPLE PIE", ["用到的母音：a e i", "沒用到：o u"]),
    # 同一個母音大小寫都出現：只能算一個
    "mixed_case": ("Anna ate", ["用到的母音：a e", "沒用到：i o u"]),
    # 出現順序和字母順序相反：要依字母順序印
    "sorted": ("up or in", ["用到的母音：i o u", "沒用到：a e"]),
    # 只用到一個
    "only_one": ("sky fun", ["用到的母音：u", "沒用到：a e i o"]),
    # 只差一個就全到
    "missing_one": ("a big blue sea", ["用到的母音：a e i u", "沒用到：o"]),
    # 五個都有：第 2 行整行換掉
    "all_vowels": ("education", ["用到的母音：a e i o u", "五個母音全都有"]),
    # 五個都有，但有大有小
    "all_mixed_case": ("Our Big IdEA", ["用到的母音：a e i o u", "五個母音全都有"]),
    # 數字和標點不是母音
    "symbols": ("No. 1, go!", ["用到的母音：o", "沒用到：a e i u"]),
}
params = pytest.mark.parametrize("text, expected", CASES.values(), ids=CASES.keys())


def line(out, number):
    """拿第 number 行（從 1 開始數）；行數不夠時給看得懂的失敗訊息。"""
    assert len(out) >= number, f"應該要有第 {number} 行，但程式只印了 {len(out)} 行：{out}"
    return out[number - 1]


class TestPrompt:
    def test_prompt_text(self):
        assert execute("Hello").startswith(PROMPT), \
            "input() 的提示文字要是「請輸入一行英文：」"


class TestUsed:
    """第 1 行：用到的母音。"""

    @params
    def test_used(self, text, expected):
        assert line(run(text), 1) == expected[0]


class TestMissing:
    """第 2 行：沒用到的母音，或「五個母音全都有」。"""

    @params
    def test_missing(self, text, expected):
        assert line(run(text), 2) == expected[1]


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, text, expected):
        assert run(text) == expected
