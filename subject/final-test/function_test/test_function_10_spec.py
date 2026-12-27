"""
函式 額外練習 5. 迴文判斷（預設參數）：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/function_test/test_function_10_spec.py -v
    pytest subject/final-test/function_test/test_function_10_spec.py -x   # 第一個失敗就停

怎麼測：
  1. 直接呼叫你的函式，檢查「回傳值」（用 print 印出來不算回傳）：
       reverse_word("Level")                     → "leveL"
       is_palindrome("Level")                    → True    沒給就是不分大小寫
       is_palindrome("Level", ignore_case=False) → False
  2. 執行整支程式，把單字餵給 input()，再比對 print 出來的每一行。
     提示文字「請輸入單字：」會先被拿掉再比對。

  輸出固定 3 行（冒號、括號都是全形）：
    第 1 行：反轉：leveL（保留原本的大小寫）
    第 2 行：迴文（不分大小寫）：True
    第 3 行：迴文（分大小寫）：False
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("function_10.py")
PROMPT = "請輸入單字："
MARK = "@@回傳值@@"


def execute(word, extra=""):
    """執行 function_10.py（extra 是接在最後面多執行的程式），回傳完整輸出。"""
    source = PROGRAM.read_text(encoding="utf-8") + "\n" + extra
    result = subprocess.run(
        [sys.executable, "-X", "utf8", "-c", source],
        input=word + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


def run(word):
    """回傳去掉提示文字後的輸出（一行一個元素）。"""
    return execute(word).replace(PROMPT, "").splitlines()


def call(expression):
    """跑完程式後再呼叫一次函式，拿到它的回傳值。"""
    # 主程式先用別的單字跑過一次：函式裡如果偷用外面的變數，這裡就會出錯
    out = execute("Xy", f"print({MARK!r} + repr({expression}))")
    value = ast.literal_eval(out.split(MARK)[-1].strip())
    assert value is not None, f"{expression} 回傳 None：是不是有一種情況忘了 return？"
    return value


class TestReverseWord:
    """reverse_word(w)：回傳反轉後的字串，保留大小寫。"""

    @pytest.mark.parametrize("word, expected", [
        ("Level", "leveL"), ("abc", "cba"), ("Python", "nohtyP"), ("a", "a"),
    ])
    def test_reverse(self, word, expected):
        assert call(f"reverse_word({word!r})") == expected


# 每組：(單字, 不分大小寫是不是迴文, 分大小寫是不是迴文)
WORDS = [
    ("Level", True, False),
    ("level", True, True),
    ("Python", False, False),
    ("Noon", True, False),      # 字數是偶數
    ("ABCba", True, False),     # 大小寫混在一起
    ("abca", False, False),     # 頭尾一樣，但中間不一樣
    ("x", True, True),          # 只有一個字
]


class TestIsPalindrome:
    """is_palindrome(w, ignore_case=True)：回傳 True 或 False。"""

    @pytest.mark.parametrize("word, ignore, strict", WORDS)
    def test_default_ignores_case(self, word, ignore, strict):
        assert call(f"is_palindrome({word!r})") is ignore, "沒給 ignore_case 時不分大小寫"

    @pytest.mark.parametrize("word, ignore, strict", WORDS)
    def test_ignore_case_true(self, word, ignore, strict):
        assert call(f"is_palindrome({word!r}, ignore_case=True)") is ignore

    @pytest.mark.parametrize("word, ignore, strict", WORDS)
    def test_ignore_case_false(self, word, ignore, strict):
        assert call(f"is_palindrome({word!r}, ignore_case=False)") is strict


class TestPrompt:
    def test_prompt_text(self):
        assert execute("Level").startswith(PROMPT), "input() 的提示文字要是「請輸入單字：」"


class TestProgram:
    """執行整支程式，輸出要完全正確。"""

    @pytest.mark.parametrize("word, expected", [
        ("Level", ["反轉：leveL", "迴文（不分大小寫）：True", "迴文（分大小寫）：False"]),
        ("noon", ["反轉：noon", "迴文（不分大小寫）：True", "迴文（分大小寫）：True"]),
        ("Python", ["反轉：nohtyP", "迴文（不分大小寫）：False", "迴文（分大小寫）：False"]),
    ], ids=["example", "both_true", "both_false"])
    def test_exact_output(self, word, expected):
        assert run(word) == expected
