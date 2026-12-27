"""
函式 實作題 3. 成績統計函式：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/function_test/test_function_3_spec.py -v
    pytest subject/final-test/function_test/test_function_3_spec.py -x   # 第一個失敗就停

怎麼測：
  1. 直接呼叫你的函式，檢查「回傳值」（用 print 印出來不算回傳）：
       stats([85, 72, 58, 95, 81]) → (95, 58, 78.2)
       順序固定是 最高分、最低分、平均
  2. 執行整支程式，把一行成績餵給 input()，再比對 print 出來的每一行。
     提示文字「請輸入成績：」會先被拿掉再比對。

  輸出固定 3 行（冒號、逗號都是全形，「1 人」中間有一個半形空格）：
    第 1 行：最高分：H，最低分：L
    第 2 行：平均：A（小數 1 位，整數也要印成 80.0）
    第 3 行：不及格：N 人（< 60 才算，剛好 60 分是及格）
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("function_3.py")
PROMPT = "請輸入成績："
MARK = "@@回傳值@@"


def execute(scores, extra=""):
    """執行 function_3.py（extra 是接在最後面多執行的程式），回傳完整輸出。"""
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
    """跑完程式後再呼叫一次函式，例如 call("stats([80, 90])")，拿到它的回傳值。"""
    out = execute("80 90", f"print({MARK!r} + repr({expression}))")
    value = ast.literal_eval(out.split(MARK)[-1].strip())
    assert value is not None, f"{expression} 回傳 None：函式裡是不是忘了 return？"
    return value


def line(out, number):
    """拿第 number 行（從 1 開始數）；行數不夠時給看得懂的失敗訊息。"""
    assert len(out) >= number, f"應該要有第 {number} 行，但程式只印了 {len(out)} 行：{out}"
    return out[number - 1]


class TestStats:
    """stats(scores)：一次回傳 (最高分, 最低分, 平均)。"""

    @pytest.mark.parametrize("scores, expected", [
        ([85, 72, 58, 95, 81], (95, 58, 78.2)),
        ([70, 80, 90], (90, 70, 80.0)),
        ([100, 9, 85], (100, 9, 64.7)),
        ([60], (60, 60, 60.0)),
    ])
    def test_stats(self, scores, expected):
        assert call(f"stats({scores})") == expected


class TestPrompt:
    def test_prompt_text(self):
        assert execute("80").startswith(PROMPT), "input() 的提示文字要是「請輸入成績：」"


# 每組：(輸入, 應該印出的 3 行)
CASES = {
    # 範例
    "example": ("85 72 58 95 81",
                ["最高分：95，最低分：58", "平均：78.2", "不及格：1 人"]),
    # 沒有人不及格，平均剛好是整數
    "all_pass": ("70 80 90",
                 ["最高分：90，最低分：70", "平均：80.0", "不及格：0 人"]),
    # 分界點：59 不及格、60 及格
    "boundary": ("59 60 61",
                 ["最高分：61，最低分：59", "平均：60.0", "不及格：1 人"]),
    # 100 和 9：要當數字比大小，不是當字串
    "as_numbers": ("100 9 85",
                   ["最高分：100，最低分：9", "平均：64.7", "不及格：1 人"]),
    # 全部不及格，而且有同分
    "all_fail": ("30 45 30",
                 ["最高分：45，最低分：30", "平均：35.0", "不及格：3 人"]),
    # 只有一個人
    "single": ("60", ["最高分：60，最低分：60", "平均：60.0", "不及格：0 人"]),
}
params = pytest.mark.parametrize("scores, expected", CASES.values(), ids=CASES.keys())


class TestLines:
    """一行一行檢查。"""

    @params
    def test_highest_and_lowest(self, scores, expected):
        assert line(run(scores), 1) == expected[0]

    @params
    def test_average(self, scores, expected):
        assert line(run(scores), 2) == expected[1]

    @params
    def test_fail_count(self, scores, expected):
        assert line(run(scores), 3) == expected[2]


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, scores, expected):
        assert run(scores) == expected
