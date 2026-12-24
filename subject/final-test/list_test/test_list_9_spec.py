"""
串列 額外練習 4. 正負數分類：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/list_test/test_list_9_spec.py -v
    pytest subject/final-test/list_test/test_list_9_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 list_9.py，把數字當成鍵盤輸入餵給 input()，
  再比對 print 出來的每一行。提示文字「請輸入數字：」會先被拿掉再比對。

  TestUsesCount 會讀你的程式碼，檢查有沒有用 count()（題目規定）。
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("list_9.py")
PROMPT = "請輸入數字："


def run(text):
    """執行 list_9.py，輸入 text，回傳去掉提示文字後的輸出（一行一個元素）。"""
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


# 每組：(輸入, 正數, 負數, 零的個數)
CASES = {
    # 範例
    "example": ("3 -1 0 5 -7 0", "[3, 5]", "[-1, -7]", 2),
    # 沒有 0
    "no_zero": ("1 -2 3", "[1, 3]", "[-2]", 0),
    # 全部是 0：0 不是正數也不是負數，兩個 list 都要是空的
    "all_zero": ("0 0 0", "[]", "[]", 3),
    # 只有正數：保留輸入順序，不要排序
    "only_positive": ("4 2 9", "[4, 2, 9]", "[]", 0),
    # 只有負數
    "only_negative": ("-5 -1 -3", "[]", "[-5, -1, -3]", 0),
    # 兩位數：要轉成 int 才能和 0 比大小
    "two_digits": ("10 -20 9", "[10, 9]", "[-20]", 0),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


class TestPrompt:
    def test_prompt_text(self):
        result = subprocess.run(
            [sys.executable, str(PROGRAM)], input="1\n",
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        assert result.stdout.startswith(PROMPT), "input() 的提示文字要是「請輸入數字：」"


class TestPositive:
    """第 1 行：正數（> 0），保留輸入順序。"""

    @params
    def test_positive(self, case):
        text, pos, _, _ = case
        assert f"正數：{pos}" in run(text)


class TestNegative:
    """第 2 行：負數（< 0），保留輸入順序。"""

    @params
    def test_negative(self, case):
        text, _, neg, _ = case
        assert f"負數：{neg}" in run(text)


class TestZeroCount:
    """第 3 行：0 有幾個。"""

    @params
    def test_zero_count(self, case):
        text, _, _, zero = case
        assert f"零有 {zero} 個" in run(text)


class TestWholeOutput:
    """三行都要對，而且順序正確、沒有多印其他東西。"""

    @params
    def test_exact_output(self, case):
        text, pos, neg, zero = case
        assert run(text) == [
            f"正數：{pos}",
            f"負數：{neg}",
            f"零有 {zero} 個",
        ]


class TestUsesCount:
    """題目規定用 list 的 count() 算 0 有幾個。"""

    def test_uses_count_method(self):
        tree = ast.parse(PROGRAM.read_text(encoding="utf-8"))
        used = any(
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "count"
            for node in ast.walk(tree)
        )
        assert used, "題目要求用 count() 算出 0 有幾個，例如 某個list.count(...)"
