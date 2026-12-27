"""
模組 實作題 1. 兩點距離（math 模組）：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/module_test/test_module_1_spec.py -v
    pytest subject/final-test/module_test/test_module_1_spec.py -x   # 第一個失敗就停

怎麼測：
  1. 檢查程式有沒有 import math（題目指定要用）。
  2. 直接呼叫你的函式，檢查「回傳值」（用 print 印出來不算回傳）：
       dist(1, 2, 4, 6) → 5.0     參數順序是 x1, y1, x2, y2
  3. 執行整支程式，把兩個點餵給 input()，再比對 print 出來的每一行。
     提示文字「點1：」「點2：」會先被拿掉再比對（數字是半形，冒號是全形）。

  輸出固定 1 行（冒號是全形，固定小數 2 位）：
    距離：5.00
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("module_1.py")
PROMPT_1 = "點1："
PROMPT_2 = "點2："
MARK = "@@回傳值@@"


def execute(point1, point2, extra=""):
    """執行 module_1.py（extra 是接在最後面多執行的程式），回傳完整輸出。"""
    source = PROGRAM.read_text(encoding="utf-8") + "\n" + extra
    result = subprocess.run(
        [sys.executable, "-X", "utf8", "-c", source],
        input=f"{point1}\n{point2}\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


def run(point1, point2):
    """回傳去掉提示文字後的輸出（一行一個元素）。"""
    out = execute(point1, point2)
    return out.replace(PROMPT_1, "").replace(PROMPT_2, "").splitlines()


def call(expression):
    """跑完程式後再呼叫一次函式，例如 call("dist(1, 2, 4, 6)")，拿到它的回傳值。"""
    # 主程式先用別的點跑過一次：函式裡如果偷用外面的變數，這裡就會出錯
    out = execute("10 20", "30 50", f"print({MARK!r} + repr({expression}))")
    value = ast.literal_eval(out.split(MARK)[-1].strip())
    assert value is not None, f"{expression} 回傳 None：函式裡是不是忘了 return？"
    return value


class TestUseMath:
    def test_import_math(self):
        tree = ast.parse(PROGRAM.read_text(encoding="utf-8"))
        modules = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                modules.update(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                modules.add(node.module)
        assert "math" in modules, "題目要求用 math 模組，記得先 import"


class TestDist:
    """dist(x1, y1, x2, y2)：回傳兩點的距離。"""

    @pytest.mark.parametrize("points, expected", [
        ("1, 2, 4, 6", 5.0),
        ("4, 6, 1, 2", 5.0),          # 兩個點對調，距離一樣
        ("0, 0, 1, 1", 2 ** 0.5),     # 1.41421…，不用四捨五入
        ("-1, -1, 2, 3", 5.0),        # 負數座標
        ("3, 5, 3, 1", 4.0),          # x 相同
        ("7, 7, 7, 7", 0.0),          # 同一個點
        ("1.5, 2, 1.5, 4.5", 2.5),    # 有小數
    ])
    def test_dist(self, points, expected):
        assert call(f"dist({points})") == pytest.approx(expected)


class TestPrompt:
    def test_prompt_text(self):
        assert execute("1 2", "4 6").startswith(PROMPT_1 + PROMPT_2), \
            "提示文字要依序是「點1：」和「點2：」"


class TestProgram:
    """執行整支程式，輸出要完全正確。"""

    @pytest.mark.parametrize("point1, point2, expected", [
        ("1 2", "4 6", "距離：5.00"),            # 範例
        ("0 0", "1 1", "距離：1.41"),            # 除不盡：小數 2 位
        ("-1 -1", "2 3", "距離：5.00"),          # 負數
        ("0.5 1.5", "2 3.5", "距離：2.50"),      # 有小數
        ("3 3", "3 3", "距離：0.00"),            # 同一個點
        ("0 0", "10 20", "距離：22.36"),
    ], ids=["example", "two_decimals", "negative", "decimal", "same_point", "bigger"])
    def test_exact_output(self, point1, point2, expected):
        assert run(point1, point2) == [expected]
