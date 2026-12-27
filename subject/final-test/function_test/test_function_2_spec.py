"""
函式 實作題 2. 判斷質數函式：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/function_test/test_function_2_spec.py -v
    pytest subject/final-test/function_test/test_function_2_spec.py -x   # 第一個失敗就停

怎麼測：
  1. 直接呼叫你的函式，檢查「回傳值」（用 print 印出來不算回傳）：
       is_prime(7) → True        is_prime(9) → False
  2. 執行整支程式，把起始、結束餵給 input()，再比對 print 出來的每一行。
     提示文字「起始：」「結束：」會先被拿掉再比對。

  輸出（冒號是全形，質數之間一個空格，由小到大）：
    有質數　：第 1 行「質數：…」、第 2 行「共 N 個」
    沒有質數：只印一行「範圍內沒有質數」
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("function_2.py")
PROMPT_START = "起始："
PROMPT_END = "結束："
MARK = "@@回傳值@@"


def execute(start, end, extra=""):
    """執行 function_2.py（extra 是接在最後面多執行的程式），回傳完整輸出。"""
    source = PROGRAM.read_text(encoding="utf-8") + "\n" + extra
    result = subprocess.run(
        [sys.executable, "-X", "utf8", "-c", source],
        input=f"{start}\n{end}\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


def run(start, end):
    """回傳去掉提示文字後的輸出（一行一個元素）。"""
    out = execute(start, end)
    return out.replace(PROMPT_START, "").replace(PROMPT_END, "").splitlines()


def call(expression):
    """跑完程式後再呼叫一次函式，例如 call("is_prime(7)")，拿到它的回傳值。"""
    out = execute(10, 30, f"print({MARK!r} + repr({expression}))")
    value = ast.literal_eval(out.split(MARK)[-1].strip())
    assert value is not None, f"{expression} 回傳 None：是不是有一種情況忘了 return？"
    return value


class TestIsPrime:
    """is_prime(n)：回傳 True 或 False。"""

    @pytest.mark.parametrize("n", [2, 3, 5, 7, 13, 29, 97])
    def test_prime(self, n):
        assert call(f"is_prime({n})") is True

    # 9、15、25、49 是奇數但不是質數，第一次試除（除以 2）除不盡
    @pytest.mark.parametrize("n", [4, 6, 9, 15, 25, 49, 100])
    def test_not_prime(self, n):
        assert call(f"is_prime({n})") is False

    @pytest.mark.parametrize("n", [0, 1, -5])
    def test_less_than_two(self, n):
        assert call(f"is_prime({n})") is False, "質數要大於 1，所以 0、1 和負數都不是質數"


class TestPrompt:
    def test_prompt_text(self):
        assert execute(10, 30).startswith(PROMPT_START + PROMPT_END), \
            "提示文字要依序是「起始：」和「結束：」"


class TestProgram:
    """執行整支程式，輸出要完全正確。"""

    @pytest.mark.parametrize("start, end, expected", [
        # 範例
        (10, 30, ["質數：11 13 17 19 23 29", "共 6 個"]),
        # 從 1 開始：1 不是質數，2 是
        (1, 10, ["質數：2 3 5 7", "共 4 個"]),
        # 頭尾剛好都是質數：兩個都要算進去
        (11, 13, ["質數：11 13", "共 2 個"]),
        # 頭尾是同一個質數
        (7, 7, ["質數：7", "共 1 個"]),
        # 沒有質數：只印一行，不印「共 0 個」
        (24, 28, ["範圍內沒有質數"]),
        (0, 1, ["範圍內沒有質數"]),
    ], ids=["example", "from_1", "both_ends", "single", "no_prime", "zero_one"])
    def test_exact_output(self, start, end, expected):
        assert run(start, end) == expected
