"""
元組 額外練習 1. 座標距離：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/tuple_test/test_tuple_1_spec.py -v
    pytest subject/final-test/tuple_test/test_tuple_1_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 tuple_1.py，把兩行座標當成鍵盤輸入餵給 input()，
  再比對 print 出來的每一行。兩個提示文字「第1點(x y)：」「第2點(x y)：」
  會先被拿掉再比對。

  TestUsesUnpacking 會讀你的程式碼，檢查有沒有用「解包」（題目規定）。
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("tuple_1.py")
PROMPTS = ["第1點(x y)：", "第2點(x y)："]


def run(p1, p2):
    """執行 tuple_1.py，依序輸入兩點，回傳去掉提示文字後的輸出（一行一個元素）。"""
    result = subprocess.run(
        [sys.executable, str(PROGRAM)],
        input=f"{p1}\n{p2}\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    out = result.stdout
    for prompt in PROMPTS:
        out = out.replace(prompt, "")
    return out.splitlines()


# 每組：(第1點輸入, 第2點輸入, 第1點 tuple, 第2點 tuple, 距離)
CASES = {
    # 範例：3-4-5 直角三角形；round(5.0, 2) 印出來是 5.0，不是 5.00
    "example": ("0 0", "3 4", "(0.0, 0.0)", "(3.0, 4.0)", "5.0"),
    # 根號 2 = 1.4142… → 1.41
    "sqrt2": ("1 1", "2 2", "(1.0, 1.0)", "(2.0, 2.0)", "1.41"),
    # 根號 5 = 2.2360… → 2.24（要四捨五入，不是直接截斷）
    "sqrt5": ("0 0", "1 2", "(0.0, 0.0)", "(1.0, 2.0)", "2.24"),
    # 有負數座標
    "negative": ("-1 -1", "2 3", "(-1.0, -1.0)", "(2.0, 3.0)", "5.0"),
    # 同一個點，距離 0
    "same_point": ("2 5", "2 5", "(2.0, 5.0)", "(2.0, 5.0)", "0.0"),
    # 輸入有小數：要用 float 不能用 int
    "decimal": ("0.5 1.5", "1 1", "(0.5, 1.5)", "(1.0, 1.0)", "0.71"),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


class TestPrompt:
    def test_prompt_text(self):
        result = subprocess.run(
            [sys.executable, str(PROGRAM)], input="0 0\n3 4\n",
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        assert result.stdout.startswith(PROMPTS[0] + PROMPTS[1]), \
            "兩次 input() 的提示文字要是「第1點(x y)：」和「第2點(x y)：」"


class TestPoints:
    """第 1、2 行：兩個點要印成 tuple（小括號），座標是 float。"""

    @params
    def test_point1(self, case):
        a, b, p1, _, _ = case
        assert f"第1點：{p1}" in run(a, b)

    @params
    def test_point2(self, case):
        a, b, _, p2, _ = case
        assert f"第2點：{p2}" in run(a, b)


class TestDistance:
    """第 3 行：兩點距離，round(…, 2)。"""

    @params
    def test_distance(self, case):
        a, b, _, _, d = case
        assert f"距離：{d}" in run(a, b)


class TestWholeOutput:
    """三行都要對，而且順序正確、沒有多印其他東西。"""

    @params
    def test_exact_output(self, case):
        a, b, p1, p2, d = case
        assert run(a, b) == [f"第1點：{p1}", f"第2點：{p2}", f"距離：{d}"]


class TestUsesUnpacking:
    """題目規定把 tuple「解包」成 x、y，例如 x1, y1 = p1。"""

    def test_uses_tuple_unpacking(self):
        tree = ast.parse(PROGRAM.read_text(encoding="utf-8"))
        used = any(
            isinstance(node, ast.Assign)
            and any(isinstance(t, ast.Tuple) for t in node.targets)
            for node in ast.walk(tree)
        )
        assert used, "題目要求把 tuple 解包，例如 x1, y1 = p1"
