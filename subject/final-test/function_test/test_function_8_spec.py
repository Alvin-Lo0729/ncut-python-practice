"""
函式 額外練習 3. 高於平均的成績：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/function_test/test_function_8_spec.py -v
    pytest subject/final-test/function_test/test_function_8_spec.py -x   # 第一個失敗就停

怎麼測：
  1. 直接呼叫你的函式，檢查「回傳值」（用 print 印出來不算回傳）：
       to_list("60 80 70")   → [60, 80, 70]
       avg([60, 80, 70, 90]) → 75.0
       above([60, 80, 70], 65) → [80, 70]
  2. 執行整支程式，把一行成績餵給 input()，再比對 print 出來的每一行。
     提示文字「請輸入成績：」會先被拿掉再比對。

  輸出固定 2 行（冒號是全形）：
    第 1 行：平均：75.0（小數 1 位）
    第 2 行：高於平均：[80, 90]（直接印出 list；沒有人高於平均就是 []）
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("function_8.py")
PROMPT = "請輸入成績："
MARK = "@@回傳值@@"


def execute(scores, extra=""):
    """執行 function_8.py（extra 是接在最後面多執行的程式），回傳完整輸出。"""
    source = PROGRAM.read_text(encoding="utf-8") + "\n" + extra
    result = subprocess.run(
        [sys.executable, "-X", "utf8", "-c", source],
        input=scores + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


def run(scores):
    """回傳去掉提示文字後的輸出（一行一個元素）。"""
    return execute(scores).replace(PROMPT, "").splitlines()


def call(expression):
    """跑完程式後再呼叫一次函式，例如 call("avg([80, 90])")，拿到它的回傳值。"""
    # 主程式先用別的成績跑過一次：函式裡如果偷用外面的變數，這裡就會出錯
    out = execute("10 20", f"print({MARK!r} + repr({expression}))")
    value = ast.literal_eval(out.split(MARK)[-1].strip())
    assert value is not None, f"{expression} 回傳 None：函式裡是不是忘了 return？"
    return value


class TestToList:
    """to_list(text)：把一行字變成整數 list。"""

    @pytest.mark.parametrize("text, expected", [
        ("60 80 70 90", [60, 80, 70, 90]),
        ("100", [100]),
        ("5  7", [5, 7]),          # 中間有兩個空格
    ])
    def test_to_list(self, text, expected):
        assert call(f"to_list({text!r})") == expected


class TestAvg:
    """avg(nums)：回傳平均。"""

    @pytest.mark.parametrize("nums, expected", [
        ([60, 80, 70, 90], 75.0),
        ([50], 50.0),
        ([70, 70, 60], 200 / 3),   # 66.666…，不用四捨五入
    ])
    def test_avg(self, nums, expected):
        assert call(f"avg({nums})") == pytest.approx(expected)


class TestAbove:
    """above(nums, limit)：回傳大於 limit 的成績。"""

    @pytest.mark.parametrize("nums, limit, expected", [
        ([60, 80, 70, 90], 75, [80, 90]),
        ([60, 80, 70, 90], 65, [80, 70, 90]),   # 照原本的順序，不用排序
        ([60, 80, 70], 80, []),                 # 剛好等於 limit 不算
        ([90, 50, 90], 60, [90, 90]),           # 同分都要留著
        ([10, 95, 20], 0, [10, 95, 20]),        # 第一個就符合，後面也要繼續找
    ])
    def test_above(self, nums, limit, expected):
        assert call(f"above({nums}, {limit})") == expected


class TestPrompt:
    def test_prompt_text(self):
        assert execute("80").startswith(PROMPT), "input() 的提示文字要是「請輸入成績：」"


class TestProgram:
    """執行整支程式，輸出要完全正確。"""

    @pytest.mark.parametrize("scores, expected", [
        # 範例
        ("60 80 70 90", ["平均：75.0", "高於平均：[80, 90]"]),
        # 平均除不盡：印小數 1 位
        ("70 70 60", ["平均：66.7", "高於平均：[70, 70]"]),
        # 大家同分：沒有人高於平均
        ("80 80 80", ["平均：80.0", "高於平均：[]"]),
        # 真正的平均是 79.96，印出來是 80.0；80 分還是高於平均
        ("79" + " 80" * 24, ["平均：80.0", f"高於平均：{[80] * 24}"]),
    ], ids=["example", "not_divisible", "all_same", "not_rounded"])
    def test_exact_output(self, scores, expected):
        assert run(scores) == expected
