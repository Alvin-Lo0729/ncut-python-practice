"""
函式 額外練習 4. 階乘與組合數：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/function_test/test_function_9_spec.py -v
    pytest subject/final-test/function_test/test_function_9_spec.py -x   # 第一個失敗就停

怎麼測：
  1. 直接呼叫你的函式，檢查「回傳值」（用 print 印出來不算回傳）：
       fact(5)       → 120
       combine(5, 2) → 10     要是整數 10，不是 10.0
  2. 執行整支程式，把 n、r 餵給 input()，再比對 print 出來的每一行。
     提示文字「n：」「r：」會先被拿掉再比對（冒號是全形）。

  輸出固定 2 行（驚嘆號、括號、逗號都是半形，「=」前後各一個半形空格）：
    第 1 行：5! = 120
    第 2 行：C(5,2) = 10（逗號後面沒有空格）
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("function_9.py")
PROMPT_N = "n："
PROMPT_R = "r："
MARK = "@@回傳值@@"


def execute(n, r, extra=""):
    """執行 function_9.py（extra 是接在最後面多執行的程式），回傳完整輸出。"""
    source = PROGRAM.read_text(encoding="utf-8") + "\n" + extra
    result = subprocess.run(
        [sys.executable, "-X", "utf8", "-c", source],
        input=f"{n}\n{r}\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


def run(n, r):
    """回傳去掉提示文字後的輸出（一行一個元素）。"""
    return execute(n, r).replace(PROMPT_N, "").replace(PROMPT_R, "").splitlines()


def call(expression):
    """跑完程式後再呼叫一次函式，例如 call("fact(5)")，拿到它的回傳值。"""
    # 主程式先用別的數字跑過一次：函式裡如果偷用外面的變數，這裡就會出錯
    out = execute(9, 4, f"print({MARK!r} + repr({expression}))")
    value = ast.literal_eval(out.split(MARK)[-1].strip())
    assert value is not None, f"{expression} 回傳 None：函式裡是不是忘了 return？"
    return value


class TestFact:
    """fact(n)：回傳 n!。"""

    @pytest.mark.parametrize("n, expected", [
        (0, 1), (1, 1), (2, 2), (3, 6), (5, 120), (10, 3628800),
    ])
    def test_fact(self, n, expected):
        assert call(f"fact({n})") == expected


class TestCombine:
    """combine(n, r)：回傳 C(n, r)，要是整數。"""

    @pytest.mark.parametrize("n, r, expected", [
        (5, 2, 10),
        (5, 0, 1),          # 一個都不選，只有 1 種
        (5, 5, 1),          # 全部都選，也只有 1 種
        (6, 1, 6),
        (10, 3, 120),
        (49, 6, 13983816),  # 大樂透：49 個號碼選 6 個
    ])
    def test_combine(self, n, r, expected):
        value = call(f"combine({n}, {r})")
        assert value == expected
        assert isinstance(value, int), f"要回傳整數 {expected}，但你回傳的是 {value!r}"


class TestPrompt:
    def test_prompt_text(self):
        assert execute(5, 2).startswith(PROMPT_N + PROMPT_R), \
            "提示文字要依序是「n：」和「r：」"


class TestProgram:
    """執行整支程式，輸出要完全正確。"""

    @pytest.mark.parametrize("n, r, expected", [
        (5, 2, ["5! = 120", "C(5,2) = 10"]),        # 範例
        (6, 6, ["6! = 720", "C(6,6) = 1"]),         # 全選
        (4, 0, ["4! = 24", "C(4,0) = 1"]),          # 都不選
        (0, 0, ["0! = 1", "C(0,0) = 1"]),           # 0! 是 1
        (10, 4, ["10! = 3628800", "C(10,4) = 210"]),
    ], ids=["example", "choose_all", "choose_none", "zero", "bigger"])
    def test_exact_output(self, n, r, expected):
        assert run(n, r) == expected
