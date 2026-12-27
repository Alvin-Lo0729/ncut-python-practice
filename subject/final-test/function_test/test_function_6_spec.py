"""
函式 額外練習 1. 溫度轉換（預設參數）：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/function_test/test_function_6_spec.py -v
    pytest subject/final-test/function_test/test_function_6_spec.py -x   # 第一個失敗就停

怎麼測：
  1. 直接呼叫你的函式，檢查「回傳值」（用 print 印出來不算回傳）：
       convert(25, unit="C") → (77.0, "F")
       convert(77, unit="F") → (25.0, "C")
       convert(100)          → (212.0, "F")   沒給 unit 就當成 "C"
  2. 執行整支程式，把溫度、單位餵給 input()，再比對 print 出來的每一行。
     提示文字「溫度：」「單位(C/F)：」會先被拿掉再比對
     （提示文字的括號是半形，冒號是全形）。

  輸出固定 2 行（溫度都有小數點；「=」前後各一個半形空格）：
    第 1 行：25.0C = 77.0F
    第 2 行：沸點換算：212.0F（不管輸入什麼都一樣）
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("function_6.py")
PROMPT_T = "溫度："
PROMPT_UNIT = "單位(C/F)："
MARK = "@@回傳值@@"


def execute(temperature, unit, extra=""):
    """執行 function_6.py（extra 是接在最後面多執行的程式），回傳完整輸出。"""
    source = PROGRAM.read_text(encoding="utf-8") + "\n" + extra
    result = subprocess.run(
        [sys.executable, "-X", "utf8", "-c", source],
        input=f"{temperature}\n{unit}\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


def run(temperature, unit):
    """回傳去掉提示文字後的輸出（一行一個元素）。"""
    out = execute(temperature, unit)
    return out.replace(PROMPT_T, "").replace(PROMPT_UNIT, "").splitlines()


def call(expression):
    """跑完程式後再呼叫一次函式，例如 call("convert(100)")，拿到它的回傳值。"""
    # 主程式先用 F 跑過一次：函式裡如果偷用外面的變數，這裡就會出錯
    out = execute("50", "F", f"print({MARK!r} + repr({expression}))")
    value = ast.literal_eval(out.split(MARK)[-1].strip())
    assert value is not None, f"{expression} 回傳 None：是不是有一種情況忘了 return？"
    return value


class TestConvert:
    """convert(t, unit="C")：一次回傳 (換算值, 新單位)。"""

    @pytest.mark.parametrize("t, expected", [
        (25, (77.0, "F")),
        (0, (32.0, "F")),
        (-40, (-40.0, "F")),
        (36.6, (97.9, "F")),       # 97.88 四捨五入到小數 1 位
    ])
    def test_c_to_f(self, t, expected):
        assert call(f'convert({t}, unit="C")') == expected

    @pytest.mark.parametrize("t, expected", [
        (77, (25.0, "C")),
        (32, (0.0, "C")),
        (100, (37.8, "C")),        # 37.777… 四捨五入到小數 1 位
        (98.6, (37.0, "C")),
    ])
    def test_f_to_c(self, t, expected):
        assert call(f'convert({t}, unit="F")') == expected

    @pytest.mark.parametrize("t, expected", [(100, (212.0, "F")), (0, (32.0, "F"))])
    def test_default_unit(self, t, expected):
        assert call(f"convert({t})") == expected, "沒給 unit 時要當成攝氏"


class TestPrompt:
    def test_prompt_text(self):
        assert execute("25", "C").startswith(PROMPT_T + PROMPT_UNIT), \
            "提示文字要依序是「溫度：」和「單位(C/F)：」"


class TestProgram:
    """執行整支程式，輸出要完全正確。"""

    @pytest.mark.parametrize("temperature, unit, first_line", [
        ("25", "c", "25.0C = 77.0F"),          # 範例：小寫 c，印出來是大寫
        ("25", "C", "25.0C = 77.0F"),
        ("77", "F", "77.0F = 25.0C"),
        ("100", "f", "100.0F = 37.8C"),        # 小寫 f
        ("36.6", "C", "36.6C = 97.9F"),        # 溫度有小數
        ("-10", "C", "-10.0C = 14.0F"),        # 零下
    ], ids=["example", "upper_c", "upper_f", "lower_f", "decimal", "negative"])
    def test_exact_output(self, temperature, unit, first_line):
        assert run(temperature, unit) == [first_line, "沸點換算：212.0F"]
