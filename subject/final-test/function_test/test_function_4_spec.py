"""
函式 實作題 4. 密碼強度檢查函式：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/function_test/test_function_4_spec.py -v
    pytest subject/final-test/function_test/test_function_4_spec.py -x   # 第一個失敗就停

怎麼測：
  1. 直接呼叫你的函式，檢查「回傳值」（用 print 印出來不算回傳）：
       check("hello2025") → ("中", ["大寫"])
       check("Hello2025") → ("強", [])
  2. 執行整支程式，把密碼餵給 input()，再比對 print 出來的每一行。
     提示文字「請輸入密碼：」會先被拿掉再比對。

  輸出固定 2 行（冒號是全形）：
    第 1 行：強度：強／中／弱
    第 2 行：缺少：…（照 長度≥8、大寫、小寫、數字 的順序，用「、」分隔；
                      全部符合時印「無」）
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("function_4.py")
PROMPT = "請輸入密碼："
MARK = "@@回傳值@@"


def execute(password, extra=""):
    """執行 function_4.py（extra 是接在最後面多執行的程式），回傳完整輸出。"""
    source = PROGRAM.read_text(encoding="utf-8") + "\n" + extra
    result = subprocess.run(
        [sys.executable, "-X", "utf8", "-c", source],
        input=password + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


def run(password):
    """回傳去掉提示文字後的輸出（一行一個元素）。"""
    return execute(password).replace(PROMPT, "").splitlines()


def call(expression):
    """跑完程式後再呼叫一次函式，例如 call("check('abc')")，拿到它的回傳值。"""
    # 主程式先用別的密碼跑過一次：函式裡如果偷用外面的變數，這裡就會出錯
    out = execute("Zz9", f"print({MARK!r} + repr({expression}))")
    value = ast.literal_eval(out.split(MARK)[-1].strip())
    assert value is not None, f"{expression} 回傳 None：函式裡是不是忘了 return？"
    return value


def line(out, number):
    """拿第 number 行（從 1 開始數）；行數不夠時給看得懂的失敗訊息。"""
    assert len(out) >= number, f"應該要有第 {number} 行，但程式只印了 {len(out)} 行：{out}"
    return out[number - 1]


# 每組：(密碼, 強度, 缺少的規則)
CASES = {
    # 範例：符合 3 項
    "example": ("hello2025", "中", ["大寫"]),
    # 4 項全部符合
    "strong": ("Hello2025", "強", []),
    # 3 項：分別缺少其他規則
    "no_lower": ("HELLO2025", "中", ["小寫"]),
    "no_digit": ("HelloWorld", "中", ["數字"]),
    "too_short": ("Ab1", "中", ["長度≥8"]),
    # 長度分界點：剛好 8 個字符合，7 個字不符合
    "length_8": ("Abcdefg1", "強", []),
    "length_7": ("Abcdef1", "中", ["長度≥8"]),
    # 2 項：弱，缺少的規則不只一個
    "only_lower": ("abcdefgh", "弱", ["大寫", "數字"]),
    "only_digit": ("12345678", "弱", ["大寫", "小寫"]),
    # 1 項
    "short_lower": ("abc", "弱", ["長度≥8", "大寫", "數字"]),
    # 0 項：全部都缺
    "nothing": ("!?", "弱", ["長度≥8", "大寫", "小寫", "數字"]),
    # 有符號也沒關係，其他規則照樣判斷
    "with_symbol": ("P@ssw0rd!", "強", []),
}
params = pytest.mark.parametrize(
    "password, level, missing", CASES.values(), ids=CASES.keys())


class TestCheck:
    """check(pw)：一次回傳 (強度, 缺少的規則 list)。"""

    @params
    def test_check(self, password, level, missing):
        assert call(f"check({password!r})") == (level, missing)


class TestPrompt:
    def test_prompt_text(self):
        assert execute("abc").startswith(PROMPT), "input() 的提示文字要是「請輸入密碼：」"


class TestProgram:
    """執行整支程式，檢查印出來的每一行。"""

    @params
    def test_level(self, password, level, missing):
        assert line(run(password), 1) == f"強度：{level}"

    @params
    def test_missing(self, password, level, missing):
        assert line(run(password), 2) == "缺少：" + ("、".join(missing) or "無")

    @params
    def test_only_two_lines(self, password, level, missing):
        out = run(password)
        assert len(out) == 2, f"應該只印 2 行，但程式印了 {len(out)} 行：{out}"
