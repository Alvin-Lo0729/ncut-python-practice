"""
模組 實作題 4. 成績分析（statistics 模組）：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/module_test/test_module_4_spec.py -v
    pytest subject/final-test/module_test/test_module_4_spec.py -x   # 第一個失敗就停

怎麼測：
  1. 檢查程式有沒有 import statistics（題目指定要用）。
  2. 執行整支程式，把一行成績餵給 input()，再比對 print 出來的每一行。
     提示文字「請輸入成績：」會先被拿掉再比對。

  輸出固定 3 行（冒號、逗號都是全形）：
    第 1 行：平均：78.2（小數 1 位，整數也要印成 80.0）
    第 2 行：中位數：81.0（小數 1 位）
    第 3 行：最高：95，最低：58（整數，沒有小數點）
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("module_4.py")
PROMPT = "請輸入成績："


def execute(scores):
    """執行 module_4.py，輸入 scores，回傳完整輸出（包含提示文字）。"""
    result = subprocess.run(
        [sys.executable, "-X", "utf8", str(PROGRAM)],
        input=scores + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


def run(scores):
    """回傳去掉提示文字後的輸出（一行一個元素）。"""
    return execute(scores).replace(PROMPT, "").splitlines()


def line(out, number):
    """拿第 number 行（從 1 開始數）；行數不夠時給看得懂的失敗訊息。"""
    assert len(out) >= number, f"應該要有第 {number} 行，但程式只印了 {len(out)} 行：{out}"
    return out[number - 1]


# 每組：(輸入, 應該印出的 3 行)
CASES = {
    # 範例
    "example": ("85 72 58 95 81",
                ["平均：78.2", "中位數：81.0", "最高：95，最低：58"]),
    # 偶數個成績：中位數是中間兩個的平均
    "even_count": ("60 75 80 89",
                   ["平均：76.0", "中位數：77.5", "最高：89，最低：60"]),
    # 平均剛好是整數：也要印小數 1 位
    "whole_mean": ("70 90 80",
                   ["平均：80.0", "中位數：80.0", "最高：90，最低：70"]),
    # 100 和 9：要當數字比，不是當字串比
    "as_numbers": ("100 9 85",
                   ["平均：64.7", "中位數：85.0", "最高：100，最低：9"]),
    # 有一個特別低：平均被拉低，中位數不受影響
    "outlier": ("0 90 90 90 90",
                ["平均：72.0", "中位數：90.0", "最高：90，最低：0"]),
    # 只有一個成績
    "single": ("88", ["平均：88.0", "中位數：88.0", "最高：88，最低：88"]),
}
params = pytest.mark.parametrize("scores, expected", CASES.values(), ids=CASES.keys())


class TestUseStatistics:
    def test_import_statistics(self):
        tree = ast.parse(PROGRAM.read_text(encoding="utf-8"))
        modules = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                modules.update(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                modules.add(node.module)
        assert "statistics" in modules, "題目要求用 statistics 模組，記得先 import"


class TestPrompt:
    def test_prompt_text(self):
        assert execute("80").startswith(PROMPT), "input() 的提示文字要是「請輸入成績：」"


class TestLines:
    """一行一行檢查。"""

    @params
    def test_mean(self, scores, expected):
        assert line(run(scores), 1) == expected[0]

    @params
    def test_median(self, scores, expected):
        assert line(run(scores), 2) == expected[1]

    @params
    def test_highest_and_lowest(self, scores, expected):
        assert line(run(scores), 3) == expected[2]


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, scores, expected):
        assert run(scores) == expected
