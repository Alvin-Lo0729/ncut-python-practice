"""
模組 實作題 2. 擲骰子統計（random 模組）：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/module_test/test_module_2_spec.py -v
    pytest subject/final-test/module_test/test_module_2_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 module_2.py，把次數餵給 input()，再比對 print 出來的每一行。
  提示文字「擲幾次：」會先被拿掉再比對；每一行最後面多一個空格沒關係。

  因為種子固定是 2026，每次擲出來的點數都一樣，所以可以比對答案。
  數字對不上時，先檢查：
    - random.seed(2026) 有沒有寫在擲骰子之前，而且只寫一次（不要放進迴圈）
    - 每擲一次，只呼叫一次 random.randint(1, 6)

  輸出固定 2 行：
    第 1 行：各點次數：1:2 2:1 3:1 4:0 5:5 6:1
            （標題的冒號是全形，1:2 的冒號是半形，中間一個空格）
    第 2 行：最多的是 5 點（數字前後各一個半形空格）
"""
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("module_2.py")
PROMPT = "擲幾次："


def execute(times):
    """執行 module_2.py，輸入要擲幾次，回傳完整輸出（包含提示文字）。"""
    result = subprocess.run(
        [sys.executable, "-X", "utf8", str(PROGRAM)],
        input=f"{times}\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


def run(times):
    """回傳去掉提示文字、行尾空格後的輸出（一行一個元素）。"""
    out = execute(times).replace(PROMPT, "")
    return [text.rstrip() for text in out.splitlines()]


def line(out, number):
    """拿第 number 行（從 1 開始數）；行數不夠時給看得懂的失敗訊息。"""
    assert len(out) >= number, f"應該要有第 {number} 行，但程式只印了 {len(out)} 行：{out}"
    return out[number - 1]


# 每組：(擲幾次, 第 1 行, 第 2 行)
CASES = {
    # 範例
    "example": (10, "各點次數：1:2 2:1 3:1 4:0 5:5 6:1", "最多的是 5 點"),
    # 只擲一次：其他點數都是 0，也要印出來
    "once": (1, "各點次數：1:1 2:0 3:0 4:0 5:0 6:0", "最多的是 1 點"),
    # 1、3、5 點各一次：平手取最小的
    "tie_of_three": (3, "各點次數：1:1 2:0 3:1 4:0 5:1 6:0", "最多的是 1 點"),
    # 1 點和 5 點都是 2 次：平手取最小的
    "tie_of_two": (6, "各點次數：1:2 2:0 3:1 4:0 5:2 6:1", "最多的是 1 點"),
    # 次數比較多
    "hundred": (100, "各點次數：1:16 2:8 3:13 4:22 5:24 6:17", "最多的是 5 點"),
}
params = pytest.mark.parametrize("times, counts, most", CASES.values(), ids=CASES.keys())


class TestPrompt:
    def test_prompt_text(self):
        assert execute(1).startswith(PROMPT), "input() 的提示文字要是「擲幾次：」"


class TestCounts:
    """第 1 行：1～6 點各出現幾次。"""

    @params
    def test_counts(self, times, counts, most):
        assert line(run(times), 1) == counts


class TestMost:
    """第 2 行：出現最多的點數，平手取較小的。"""

    @params
    def test_most(self, times, counts, most):
        assert line(run(times), 2) == most


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, times, counts, most):
        assert run(times) == [counts, most]


class TestSeed:
    def test_same_result_every_time(self):
        first, second = execute(50), execute(50)
        assert first, "程式沒有印出任何東西"
        assert first == second, "每次執行結果都不同：是不是忘了 random.seed(2026)？"
