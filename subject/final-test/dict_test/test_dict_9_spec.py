"""
字典 額外練習 4. 商品庫存：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/dict_test/test_dict_9_spec.py -v
    pytest subject/final-test/dict_test/test_dict_9_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 dict_9.py，把每一行輸入（「商品 數量」……最後是 end）餵給 input()，
  再比對 print 出來的每一行。提示文字「訂單（商品 數量）：」會先被拿掉再比對。

  輸出分成兩部分：
    前面：每筆訂單一行（出貨／庫存不足／沒有賣）
    最後 3 行：全部庫存「商品: 數量」

  TestOtherStock 會偷偷把你程式裡 `stock = {...}` 那一行換成別的庫存
  再執行，檢查你的程式不是「看著答案寫死」。所以請保留 `stock` 這個變數名稱。
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("dict_9.py")
PROMPT = "訂單（商品 數量）："


def execute(lines, stock=None):
    """執行 dict_9.py，回傳原始 stdout；給 stock 時先把 stock = {...} 換掉。"""
    source = PROGRAM.read_text(encoding="utf-8")
    if stock is not None:
        tree = ast.parse(source)
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "stock" for t in node.targets
            ):
                node.value = ast.parse(repr(stock), mode="eval").body
                break
        else:
            pytest.fail("程式裡找不到 stock = {...} 這一行，請保留變數名稱 stock")
        source = ast.unparse(tree)
    result = subprocess.run(
        [sys.executable, "-c", source],
        input="\n".join(lines) + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


def run(lines, stock=None):
    """去掉提示文字後的每一行輸出。"""
    return execute(lines, stock).replace(PROMPT, "").splitlines()


# 每組：(輸入的每一行, 每筆訂單的訊息, 最後的庫存 3 行)
CASES = {
    # 範例
    "example": (["pen 4", "book 5", "mug 1", "book 3", "end"],
                ["pen 出貨 4，剩 6", "book 庫存不足，只剩 3",
                 "mug 沒有賣", "book 出貨 3，剩 0"],
                ["pen: 6", "book: 0", "cup: 5"]),
    # 一開始就 end：沒有訂單，庫存原封不動
    "end_immediately": (["end"], [], ["pen: 10", "book: 3", "cup: 5"]),
    # 剛好買完：數量等於庫存可以出貨
    "exact_stock": (["cup 5", "end"], ["cup 出貨 5，剩 0"],
                    ["pen: 10", "book: 3", "cup: 0"]),
    # 多買 1 個就不夠：庫存不足時不能扣
    "one_over": (["cup 6", "end"], ["cup 庫存不足，只剩 5"],
                 ["pen: 10", "book: 3", "cup: 5"]),
    # 同一個商品一直買：每次都要用「扣過之後」的庫存判斷
    "repeat_orders": (["pen 3", "pen 3", "pen 3", "pen 3", "end"],
                      ["pen 出貨 3，剩 7", "pen 出貨 3，剩 4",
                       "pen 出貨 3，剩 1", "pen 庫存不足，只剩 1"],
                      ["pen: 1", "book: 3", "cup: 5"]),
    # 賣完之後再買：剩 0 也是庫存不足
    "sold_out": (["book 3", "book 1", "end"],
                 ["book 出貨 3，剩 0", "book 庫存不足，只剩 0"],
                 ["pen: 10", "book: 0", "cup: 5"]),
    # 字典的 key 分大小寫：Pen 不是 pen；沒賣的商品也不能被加進庫存
    "case_sensitive": (["Pen 1", "end"], ["Pen 沒有賣"],
                       ["pen: 10", "book: 3", "cup: 5"]),
    # 數量要轉成數字比較：字串比較的話 "10" < "3"
    "compare_as_number": (["pen 10", "end"], ["pen 出貨 10，剩 0"],
                          ["pen: 0", "book: 3", "cup: 5"]),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


class TestPrompt:
    def test_prompt_text(self):
        assert execute(["pen 1", "end"]).startswith(PROMPT + "pen 出貨 1，剩 9\n" + PROMPT), \
            "每次 input() 的提示文字要是「訂單（商品 數量）：」"


class TestOrders:
    """前面：每筆訂單一行。"""

    @params
    def test_order_lines(self, case):
        lines, orders, _ = case
        out = run(lines)
        assert len(out) >= 3, f"最後至少要印出 3 行庫存，實際只印了 {len(out)} 行：{out}"
        assert out[:-3] == orders


class TestFinalStock:
    """最後 3 行：全部庫存，順序和字典一樣。"""

    @params
    def test_final_stock(self, case):
        lines, _, final = case
        assert run(lines)[-3:] == final


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, case):
        lines, orders, final = case
        assert run(lines) == orders + final


class TestOtherStock:
    """換一份庫存也要對：最後要走訪字典印出，不能寫死 3 行。"""

    def test_other_stock(self):
        assert run(["tea 1", "pen 1", "tea 2", "end"], {"tea": 2}) == [
            "tea 出貨 1，剩 1", "pen 沒有賣", "tea 庫存不足，只剩 1", "tea: 1",
        ]


class TestUsesWhile:
    """題目指定用 while 反覆輸入。"""

    def test_uses_while(self):
        tree = ast.parse(PROGRAM.read_text(encoding="utf-8"))
        assert any(isinstance(n, ast.While) for n in ast.walk(tree)), \
            "題目要求用 while 迴圈反覆輸入"
