"""
模組 實作題 3. 猜數字遊戲（random 模組）：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/module_test/test_module_3_spec.py -v
    pytest subject/final-test/module_test/test_module_3_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 module_3.py，把每次猜的數字依序餵給 input()，
  再比對 print 出來的每一行。提示文字「猜 1~100：」會先被拿掉再比對
  （「猜」後面有一個半形空格，~ 是半形，冒號是全形）。

  每猜一次印一行：
    太大了　或　太小了
    答對了！共猜 4 次（驚嘆號是全形，數字前後各一個半形空格）

  TestOtherAnswer 會把 random.seed(15) 換成別的種子再執行，答案就不是 27 了，
  檢查你的程式是真的用 random.randint(1, 100) 出題，不是把 27 寫死。
"""
import random
import re
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("module_3.py")
PROMPT = "猜 1~100："


def execute(guesses, seed=15):
    """執行 module_3.py，依序輸入 guesses，回傳完整輸出（包含提示文字）。"""
    source = PROGRAM.read_text(encoding="utf-8")
    if seed != 15:
        # 只換程式碼，不換最上面的題目說明
        source, count = re.subn(r"^(\s*(?:random\.)?seed\()\s*15\s*\)", rf"\g<1>{seed})",
                                source, flags=re.MULTILINE)
        assert count == 1, "程式裡找不到單獨一行的 random.seed(15)"
    try:
        result = subprocess.run(
            [sys.executable, "-X", "utf8", "-c", source],
            input="".join(f"{guess}\n" for guess in guesses),
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=5,
        )
    except subprocess.TimeoutExpired:
        pytest.fail("程式跑超過 5 秒：是不是無窮迴圈？（迴圈裡有再問一次嗎？）")
    assert result.returncode == 0, (
        f"程式執行出錯（EOFError 代表猜中之後還在問）：\n{result.stderr}"
    )
    return result.stdout


def run(guesses, seed=15):
    """回傳去掉提示文字後的輸出（一行一個元素）。"""
    return execute(guesses, seed).replace(PROMPT, "").splitlines()


class TestPrompt:
    def test_prompt_every_time(self):
        out = execute([50, 27])
        assert out.startswith(PROMPT), "input() 的提示文字要是「猜 1~100：」"
        assert out.count(PROMPT) == 2, "猜了 2 次，每次都要有提示文字"


class TestGame:
    """答案是 27，輸出要完全正確。"""

    @pytest.mark.parametrize("guesses, expected", [
        # 範例
        ([50, 25, 37, 27], ["太大了", "太小了", "太大了", "答對了！共猜 4 次"]),
        # 第一次就猜中：算 1 次
        ([27], ["答對了！共猜 1 次"]),
        # 只差 1
        ([28, 26, 27], ["太大了", "太小了", "答對了！共猜 3 次"]),
        # 範圍的頭尾
        ([1, 100, 27], ["太小了", "太大了", "答對了！共猜 3 次"]),
        # 猜一樣的數字也要算次數
        ([10, 10, 27], ["太小了", "太小了", "答對了！共猜 3 次"]),
        # 9 比 27 小：要當數字比，不是當字串比
        ([9, 27], ["太小了", "答對了！共猜 2 次"]),
    ], ids=["example", "first_try", "off_by_one", "range_ends", "same_guess", "as_numbers"])
    def test_exact_output(self, guesses, expected):
        assert run(guesses) == expected

    def test_stops_after_correct(self):
        # 猜中之後就算還有輸入，也不能再問
        assert run([27, 50, 60]) == ["答對了！共猜 1 次"]


class TestOtherAnswer:
    """換成別的種子，答案不是 27，遊戲也要正常。"""

    @pytest.mark.parametrize("seed", [1, 7, 2026])
    def test_other_seed(self, seed):
        answer = random.Random(seed).randint(1, 100)
        assert run([0, 101, answer], seed) == ["太小了", "太大了", "答對了！共猜 3 次"]
