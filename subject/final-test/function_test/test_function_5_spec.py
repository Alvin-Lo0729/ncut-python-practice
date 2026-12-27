"""
函式 實作題 5. 購物車結帳函式：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/function_test/test_function_5_spec.py -v
    pytest subject/final-test/function_test/test_function_5_spec.py -x   # 第一個失敗就停

怎麼測：
  1. 直接呼叫你的函式，檢查「回傳值」（用 print 印出來不算回傳）：
       checkout({"pen": 2}, {"pen": 15})               → 30
       checkout({"pen": 2}, {"pen": 15}, discount=0.9) → 27
     測試會傳別的購物車和價目表進去，所以函式裡只能用參數。
  2. 執行整支程式，把商品、數量依序餵給 input()，再比對 print 出來的每一行。
     提示文字「商品：」「數量：」會先被拿掉再比對。

  輸出（冒號是全形，數字和「元」中間有一個半形空格）：
    沒賣的商品：X 沒有賣（輸入當下就印）
    倒數第 2 行：原價：N 元
    最後一行　：會員價：N 元
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("function_5.py")
PROMPT_ITEM = "商品："
PROMPT_COUNT = "數量："
MARK = "@@回傳值@@"


def execute(inputs, extra=""):
    """執行 function_5.py（extra 是接在最後面多執行的程式），回傳完整輸出。"""
    source = PROGRAM.read_text(encoding="utf-8") + "\n" + extra
    try:
        result = subprocess.run(
            [sys.executable, "-X", "utf8", "-c", source],
            input="\n".join(inputs) + "\n",
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=5,
        )
    except subprocess.TimeoutExpired:
        pytest.fail("程式跑超過 5 秒：是不是無窮迴圈？（迴圈裡有再問一次商品嗎？）")
    assert result.returncode == 0, (
        "程式執行出錯（EOFError 代表問了太多次，"
        f"例如輸入 end 或沒賣的商品後還在問數量）：\n{result.stderr}"
    )
    return result.stdout


def run(inputs):
    """回傳去掉提示文字後的輸出（一行一個元素）。"""
    out = execute(inputs)
    return out.replace(PROMPT_ITEM, "").replace(PROMPT_COUNT, "").splitlines()


def call(expression):
    """跑完程式後再呼叫一次函式，拿到它的回傳值。"""
    out = execute(["cup", "1", "end"], f"print({MARK!r} + repr({expression}))")
    value = ast.literal_eval(out.split(MARK)[-1].strip())
    assert value is not None, f"{expression} 回傳 None：函式裡是不是忘了 return？"
    return value


class TestCheckout:
    """checkout(cart, prices, discount=1.0)：回傳總金額。"""

    def test_default_discount(self):
        assert call('checkout({"pen": 2, "book": 1}, {"pen": 15, "book": 120})') == 150

    def test_keyword_discount(self):
        assert call('checkout({"pen": 2, "book": 1}, {"pen": 15, "book": 120}, '
                    'discount=0.9)') == 135

    def test_other_discount(self):
        # 不能把 0.9 寫死在函式裡
        assert call('checkout({"pen": 2, "book": 1}, {"pen": 15, "book": 120}, '
                    'discount=0.5)') == 75

    def test_other_prices(self):
        # 傳進去的價目表和檔案裡的 prices 不一樣，要用傳進去的
        assert call('checkout({"pen": 2, "tea": 3}, {"pen": 10, "tea": 25})') == 95

    def test_only_items_in_cart(self):
        # 價目表有、但沒買的商品不能算錢
        assert call('checkout({"tea": 1}, {"pen": 10, "tea": 25})') == 25

    def test_round_up(self):
        # 33 * 0.9 = 29.7 → 30
        assert call('checkout({"a": 1}, {"a": 33}, discount=0.9)') == 30

    def test_round_down(self):
        # 37 * 0.9 = 33.3 → 33
        assert call('checkout({"a": 1}, {"a": 37}, discount=0.9)') == 33


class TestPrompt:
    def test_prompt_text(self):
        out = execute(["pen", "2", "end"])
        assert out.startswith(PROMPT_ITEM + PROMPT_COUNT + PROMPT_ITEM), \
            "提示文字要依序是「商品：」「數量：」「商品：」"

    def test_not_sold_does_not_ask_count(self):
        out = execute(["pizza", "end"])
        assert out.count(PROMPT_ITEM) == 2 and PROMPT_COUNT not in out, \
            "沒賣的商品不用問數量，直接問下一個商品"


class TestProgram:
    """執行整支程式，輸出要完全正確。"""

    @pytest.mark.parametrize("inputs, expected", [
        # 範例
        (["pen", "2", "book", "1", "end"],
         ["原價：150 元", "會員價：135 元"]),
        # 同一商品分兩次買：數量要累加（2 + 4 = 6 枝），不是蓋掉
        (["pen", "2", "book", "1", "pen", "4", "end"],
         ["原價：210 元", "會員價：189 元"]),
        # 沒賣的商品：印訊息，不影響金額
        (["pizza", "cup", "2", "end"],
         ["pizza 沒有賣", "原價：160 元", "會員價：144 元"]),
        # 買到一半輸入沒賣的，後面還能繼續買
        (["cup", "1", "tea", "milk", "book", "2", "end"],
         ["tea 沒有賣", "milk 沒有賣", "原價：320 元", "會員價：288 元"]),
        # 三種都買
        (["pen", "2", "book", "1", "cup", "1", "end"],
         ["原價：230 元", "會員價：207 元"]),
        # 什麼都沒買
        (["end"], ["原價：0 元", "會員價：0 元"]),
    ], ids=["example", "accumulate", "not_sold", "not_sold_middle", "all_items", "nothing"])
    def test_exact_output(self, inputs, expected):
        assert run(inputs) == expected
