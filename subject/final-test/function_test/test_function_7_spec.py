"""
函式 額外練習 2. 等第換算（回傳多值＋集合）：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/function_test/test_function_7_spec.py -v
    pytest subject/final-test/function_test/test_function_7_spec.py -x   # 第一個失敗就停

怎麼測：
  1. 直接呼叫你的函式，檢查「回傳值」（用 print 印出來不算回傳）：
       grade(95)             → ("A", True)
       grade(58)             → ("F", False)
       summary([95, 58, 91]) → (["A", "F"], 1)
  2. 執行整支程式，把一行成績餵給 input()，再比對 print 出來的每一行。
     提示文字「請輸入成績：」會先被拿掉再比對。

  輸出（冒號、括號都是全形；數字和「分」「人」中間有一個半形空格）：
    每個成績一行：95 分：A（及格）　或　58 分：F（不及格）
    倒數第 2 行　：出現的等第：A F（不重複、依字母順序，中間一個空格）
    最後一行　　：不及格：N 人
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("function_7.py")
PROMPT = "請輸入成績："
MARK = "@@回傳值@@"


def execute(scores, extra=""):
    """執行 function_7.py（extra 是接在最後面多執行的程式），回傳完整輸出。"""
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
    """跑完程式後再呼叫一次函式，例如 call("grade(95)")，拿到它的回傳值。"""
    # 主程式先用別的成績跑過一次：函式裡如果偷用外面的變數，這裡就會出錯
    out = execute("75 45", f"print({MARK!r} + repr({expression}))")
    value = ast.literal_eval(out.split(MARK)[-1].strip())
    assert value is not None, f"{expression} 回傳 None：函式裡是不是忘了 return？"
    return value


class TestGrade:
    """grade(score)：一次回傳 (等第, 是否及格)，每個分界點的兩邊都檢查。"""

    @pytest.mark.parametrize("score, expected", [
        (100, ("A", True)), (90, ("A", True)),
        (89, ("B", True)), (80, ("B", True)),
        (79, ("C", True)), (70, ("C", True)),
        (69, ("D", True)), (60, ("D", True)),
        (59, ("F", False)), (0, ("F", False)),
    ])
    def test_grade(self, score, expected):
        assert call(f"grade({score})") == expected


class TestSummary:
    """summary(scores)：一次回傳 (出現過的等第 list, 不及格人數)。"""

    @pytest.mark.parametrize("scores, expected", [
        ([95, 82, 58, 71, 60], (["A", "B", "C", "D", "F"], 1)),
        ([95, 58, 91], (["A", "F"], 1)),              # A 出現兩次只留一個
        ([65, 85, 99], (["A", "B", "D"], 0)),         # 要依字母排序
        ([10, 20, 30], (["F"], 3)),                   # 等第只有一個，但不及格有 3 人
        ([88], (["B"], 0)),
    ])
    def test_summary(self, scores, expected):
        assert call(f"summary({scores})") == expected


class TestPrompt:
    def test_prompt_text(self):
        assert execute("80").startswith(PROMPT), "input() 的提示文字要是「請輸入成績：」"


class TestProgram:
    """執行整支程式，輸出要完全正確。"""

    @pytest.mark.parametrize("scores, expected", [
        # 範例
        ("95 82 58 71 60",
         ["95 分：A（及格）", "82 分：B（及格）", "58 分：F（不及格）",
          "71 分：C（及格）", "60 分：D（及格）",
          "出現的等第：A B C D F", "不及格：1 人"]),
        # 沒有人不及格：印 0 人
        ("90 85",
         ["90 分：A（及格）", "85 分：B（及格）",
          "出現的等第：A B", "不及格：0 人"]),
        # 等第重複：總結只列一次，但人數都要算
        ("40 92 50 92",
         ["40 分：F（不及格）", "92 分：A（及格）", "50 分：F（不及格）", "92 分：A（及格）",
          "出現的等第：A F", "不及格：2 人"]),
        # 只有一個人
        ("59", ["59 分：F（不及格）", "出現的等第：F", "不及格：1 人"]),
    ], ids=["example", "all_pass", "repeated", "single"])
    def test_exact_output(self, scores, expected):
        assert run(scores) == expected
