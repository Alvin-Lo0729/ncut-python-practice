"""
字典 額外練習 2. 通訊錄查詢：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/dict_test/test_dict_7_spec.py -v
    pytest subject/final-test/dict_test/test_dict_7_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 dict_7.py，把每一行輸入（姓名、電話……最後是 end）餵給 input()，
  再比對 print 出來的每一行。提示文字「查詢姓名：」「查無 X，請輸入電話新增：」
  會先被拿掉再比對（TestPrompt 另外檢查提示文字本身）。

  TestOtherBook 會偷偷把你程式裡 `book = {...}` 那一行換成別的通訊錄
  再執行，檢查你的程式不是「看著答案寫死」。所以請保留 `book` 這個變數名稱。
"""
import ast
import re
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("dict_7.py")
PROMPT_RE = re.compile(r"查詢姓名：|查無 \S+，請輸入電話新增：")


def execute(lines, book=None):
    """執行 dict_7.py，回傳原始 stdout；給 book 時先把 book = {...} 換掉。"""
    source = PROGRAM.read_text(encoding="utf-8")
    if book is not None:
        tree = ast.parse(source)
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "book" for t in node.targets
            ):
                node.value = ast.parse(repr(book), mode="eval").body
                break
        else:
            pytest.fail("程式裡找不到 book = {...} 這一行，請保留變數名稱 book")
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


def run(lines, book=None):
    """去掉提示文字後的每一行輸出。"""
    return PROMPT_RE.sub("", execute(lines, book)).splitlines()


AMY = "Amy 的電話：0912-111-222"
BOB = "Bob 的電話：0933-444-555"

# 每組：(輸入的每一行, 預期輸出)
CASES = {
    # 範例：Eva 新增後再查一次就查得到
    "example": (["Amy", "Eva", "0955-666-777", "Eva", "end"],
                [AMY, "已新增 Eva", "Eva 的電話：0955-666-777",
                 "共查詢 3 次，通訊錄有 3 人"]),
    # 一開始就 end：一次都沒查，end 不能算一次
    "end_immediately": (["end"], ["共查詢 0 次，通訊錄有 2 人"]),
    # 全部都查得到：人數不變，同一個人查兩次也算兩次
    "all_found": (["Amy", "Bob", "Amy", "end"],
                  [AMY, BOB, AMY, "共查詢 3 次，通訊錄有 2 人"]),
    # 連續新增兩個人：人數要跟著變
    "add_two": (["Cat", "0911-000-111", "Dan", "0922-000-222", "end"],
                ["已新增 Cat", "已新增 Dan", "共查詢 2 次，通訊錄有 4 人"]),
    # 字典的 key 分大小寫：amy 和 Amy 是不同的人
    "case_sensitive": (["amy", "0900-000-000", "Amy", "end"],
                       ["已新增 amy", AMY, "共查詢 2 次，通訊錄有 3 人"]),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


class TestPrompt:
    def test_prompts(self):
        assert execute(["Eva", "0955-666-777", "end"]) == (
            "查詢姓名：查無 Eva，請輸入電話新增：已新增 Eva\n"
            "查詢姓名：共查詢 1 次，通訊錄有 3 人\n"
        ), "問姓名要顯示「查詢姓名：」，查不到時要顯示「查無 Eva，請輸入電話新增：」"


class TestLookup:
    """前面幾行：每次查詢的結果（查到的電話／已新增）。"""

    @params
    def test_lookup_lines(self, case):
        lines, expected = case
        out = run(lines)
        assert out, "沒有任何輸出"
        assert out[:-1] == expected[:-1]


class TestSummary:
    """最後一行：「共查詢 N 次，通訊錄有 M 人」。"""

    @params
    def test_last_line(self, case):
        lines, expected = case
        out = run(lines)
        assert out, "沒有任何輸出"
        assert out[-1] == expected[-1]


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, case):
        lines, expected = case
        assert run(lines) == expected


class TestOtherBook:
    """換一本通訊錄也要對：人數要用 len() 問字典，不能寫死。"""

    def test_other_book(self):
        assert run(["Zoe", "Amy", "0911-222-333", "end"],
                   {"Zoe": "0988-777-666"}) == [
            "Zoe 的電話：0988-777-666", "已新增 Amy", "共查詢 2 次，通訊錄有 2 人",
        ]


class TestUsesWhile:
    """題目指定用 while 反覆輸入。"""

    def test_uses_while(self):
        tree = ast.parse(PROGRAM.read_text(encoding="utf-8"))
        assert any(isinstance(n, ast.While) for n in ast.walk(tree)), \
            "題目要求用 while 迴圈反覆輸入"
