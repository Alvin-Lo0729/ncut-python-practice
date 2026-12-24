"""
集合 實作題 5. 標籤搜尋：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/set_test/test_set_5_spec.py -v
    pytest subject/final-test/set_test/test_set_5_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 set_5.py，把標籤一個一個餵給 input()（最後一個是 end），
  再比對 print 出來的每一行。提示文字「請輸入標籤：」會先被拿掉再比對。

  每輸入一個標籤印一行，end 不印：
    找得到：「商品：…」（全形冒號，商品之間一個空格，依字母順序）
    找不到：「沒有商品有這個標籤」

  TestOtherTags 會偷偷把你程式裡 `tags = {...}` 那一段換成別的資料
  再執行，檢查你的程式不是「看著答案寫死」。所以請保留 `tags` 這個變數名稱。
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("set_5.py")
PROMPT = "請輸入標籤："
NOT_FOUND = "沒有商品有這個標籤"


def execute(searches, tags=None):
    """執行 set_5.py，依序輸入 searches 再輸入 end，回傳原始輸出。"""
    source = PROGRAM.read_text(encoding="utf-8")
    if tags is not None:
        tree = ast.parse(source)
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "tags" for t in node.targets
            ):
                node.value = ast.parse(repr(tags), mode="eval").body
                break
        else:
            pytest.fail("程式裡找不到 tags = {...} 這一段，請保留變數名稱 tags")
        source = ast.unparse(tree)
    try:
        result = subprocess.run(
            [sys.executable, "-c", source],
            input="\n".join([*searches, "end"]) + "\n",
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=5,
        )
    except subprocess.TimeoutExpired:
        pytest.fail("程式跑超過 5 秒：是不是無窮迴圈？（迴圈裡有再問一次標籤嗎？）")
    assert result.returncode == 0, (
        f"程式執行出錯（EOFError 代表輸入 end 後還在問標籤）：\n{result.stderr}"
    )
    return result.stdout


def run(searches, tags=None):
    """執行程式，回傳去掉提示文字後的輸出（一行一個元素）。"""
    return execute(searches, tags).replace(PROMPT, "").splitlines()


class TestPrompt:
    def test_prompt_text(self):
        assert execute([]).startswith(PROMPT), "input() 的提示文字要是「請輸入標籤：」"

    def test_asks_every_time(self):
        # 2 個標籤 + end，總共要問 3 次
        assert execute(["office", "food"]).count(PROMPT) == 3


class TestFound:
    """找得到：印「商品：…」，商品名稱依字母順序。"""

    @pytest.mark.parametrize("tag, products", [
        # 字典裡 pen 排在 laptop 前面，phone 排在 mug 前面，印出來要重新排序
        ("office", "laptop pen"),
        ("cheap", "mug pen"),
        ("tech", "laptop phone"),
        ("gift", "mug phone"),
    ], ids=["office", "cheap", "tech", "gift"])
    def test_found(self, tag, products):
        assert run([tag]) == [f"商品：{products}"]


class TestNotFound:
    """找不到：印「沒有商品有這個標籤」。"""

    def test_unknown_tag(self):
        assert run(["food"]) == [NOT_FOUND]

    def test_product_name_is_not_a_tag(self):
        # pen 是商品名稱（key），不是標籤：要找的是 value 那個集合
        assert run(["pen"]) == [NOT_FOUND]

    def test_part_of_tag(self):
        # 標籤要整個相同，off 不是 office
        assert run(["off"]) == [NOT_FOUND]

    def test_case_sensitive(self):
        # 大小寫要完全相同，Office 不是 office
        assert run(["Office"]) == [NOT_FOUND]


class TestManySearches:
    """連續搜尋很多次。"""

    def test_example(self):
        assert run(["office", "food"]) == ["商品：laptop pen", NOT_FOUND]

    def test_results_do_not_pile_up(self):
        # 每次搜尋都要重新開始找，上一次的結果不能留到下一次
        assert run(["office", "gift", "food"]) == [
            "商品：laptop pen", "商品：mug phone", NOT_FOUND]

    def test_same_tag_twice(self):
        assert run(["tech", "tech"]) == ["商品：laptop phone", "商品：laptop phone"]

    def test_end_immediately(self):
        # 一開始就輸入 end：只問一次，什麼結果都不印
        out = execute([])
        assert out.count(PROMPT) == 1
        assert out.replace(PROMPT, "").splitlines() == []


class TestOtherTags:
    """換一份商品資料也要對。"""

    OTHER = {"tea": {"drink", "hot"}, "cola": {"drink"}, "apple": {"fruit"}}

    def test_two_products(self):
        assert run(["drink"], self.OTHER) == ["商品：cola tea"]

    def test_one_product(self):
        assert run(["fruit"], self.OTHER) == ["商品：apple"]

    def test_original_tag_gone(self):
        # 換掉之後原本的 office 就找不到了
        assert run(["office"], self.OTHER) == [NOT_FOUND]
