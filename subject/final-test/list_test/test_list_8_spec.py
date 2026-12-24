"""
串列 額外練習 3. 去除重複但保留順序：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/list_test/test_list_8_spec.py -v
    pytest subject/final-test/list_test/test_list_8_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 list_8.py，把單字當成鍵盤輸入餵給 input()，
  再比對 print 出來的每一行。提示文字「請輸入清單：」會先被拿掉再比對。

  TestNoSet 會讀你的程式碼，檢查有沒有用到 set（題目規定不能用）。
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("list_8.py")
PROMPT = "請輸入清單："


def run(text):
    """執行 list_8.py，輸入 text，回傳去掉提示文字後的輸出（一行一個元素）。"""
    result = subprocess.run(
        [sys.executable, str(PROGRAM)],
        input=text + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout.replace(PROMPT, "").splitlines()


# 每組：(輸入, 去重後的 list, 移除幾個)
CASES = {
    # 範例
    "example": ("pen book pen cup book pen", "['pen', 'book', 'cup']", 3),
    # 沒有重複：一個都不用移除
    "no_dup": ("a b c", "['a', 'b', 'c']", 0),
    # 全部一樣：只留第一個
    "all_same": ("x x x x", "['x']", 3),
    # 順序陷阱：用 set 或 sorted 會變成 apple banana cup
    "keep_order": ("cup apple cup banana apple", "['cup', 'apple', 'banana']", 2),
    # 大小寫視為不同的字
    "case": ("Pen pen", "['Pen', 'pen']", 0),
    # 只有一個字
    "single": ("pen", "['pen']", 0),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


class TestPrompt:
    def test_prompt_text(self):
        result = subprocess.run(
            [sys.executable, str(PROGRAM)], input="a\n",
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        assert result.stdout.startswith(PROMPT), "input() 的提示文字要是「請輸入清單：」"


class TestDedup:
    """第 1 行：去重後的 list，保留第一次出現的順序。"""

    @params
    def test_dedup_keep_order(self, case):
        text, result, _ = case
        assert f"去重後（保留順序）：{result}" in run(text)


class TestRemovedCount:
    """第 2 行：移除了幾個重複。"""

    @params
    def test_removed_count(self, case):
        text, _, removed = case
        assert f"共移除 {removed} 個重複" in run(text)


class TestWholeOutput:
    """兩行都要對，而且順序正確、沒有多印其他東西。"""

    @params
    def test_exact_output(self, case):
        text, result, removed = case
        assert run(text) == [
            f"去重後（保留順序）：{result}",
            f"共移除 {removed} 個重複",
        ]


class TestNoSet:
    """題目規定不能用 set，要用 list 和 in。"""

    def test_does_not_use_set(self):
        tree = ast.parse(PROGRAM.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            assert not (isinstance(node, ast.Name) and node.id == "set"), \
                f"第 {node.lineno} 行用到了 set()，這題要用 list 和 in"
            assert not isinstance(node, (ast.Set, ast.SetComp)), \
                f"第 {node.lineno} 行用到了集合 {{...}}，這題要用 list 和 in"
