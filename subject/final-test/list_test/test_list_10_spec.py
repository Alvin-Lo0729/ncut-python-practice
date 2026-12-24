"""
串列 額外練習 5. 乘法三角形：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/list_test/test_list_10_spec.py -v
    pytest subject/final-test/list_test/test_list_10_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 list_10.py，把層數當成鍵盤輸入餵給 input()，
  再比對 print 出來的每一行。提示文字「請輸入層數：」會先被拿掉再比對。
"""
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("list_10.py")
PROMPT = "請輸入層數："


def run(text):
    """執行 list_10.py，輸入 text，回傳去掉提示文字後的輸出（一行一個元素）。"""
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


SIX_LAYERS = [
    "[1]",
    "[2, 4]",
    "[3, 6, 9]",
    "[4, 8, 12, 16]",
    "[5, 10, 15, 20, 25]",
    "[6, 12, 18, 24, 30, 36]",
]


class TestPrompt:
    def test_prompt_text(self):
        result = subprocess.run(
            [sys.executable, str(PROGRAM)], input="1\n",
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        assert result.stdout.startswith(PROMPT), "input() 的提示文字要是「請輸入層數：」"


class TestEachLayer:
    """輸入 6 時，逐層檢查：第 i 層是 i×1、i×2 … i×i。"""

    @pytest.mark.parametrize("i", range(1, 7), ids=[f"layer{i}" for i in range(1, 7)])
    def test_layer(self, i):
        lines = run("6")
        assert len(lines) >= i, f"只印了 {len(lines)} 層，看不到第 {i} 層"
        assert lines[i - 1] == SIX_LAYERS[i - 1]


class TestLayerCount:
    """輸入幾層就印幾行，不能多也不能少。"""

    @pytest.mark.parametrize("n", [1, 2, 4, 6])
    def test_number_of_lines(self, n):
        assert len(run(str(n))) == n


class TestWholeOutput:
    """整體輸出完全正確。"""

    def test_example_4(self):
        # 範例
        assert run("4") == SIX_LAYERS[:4]

    def test_only_1(self):
        # 只有 1 層：第 1 層也要是 list，印成 [1]，不是 1
        assert run("1") == ["[1]"]

    def test_2(self):
        assert run("2") == SIX_LAYERS[:2]

    def test_6(self):
        assert run("6") == SIX_LAYERS
