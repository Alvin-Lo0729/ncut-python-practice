"""
集合 額外練習 4. 重複 ID 檢查：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/set_test/test_set_9_spec.py -v
    pytest subject/final-test/set_test/test_set_9_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 set_9.py，把每個 ID 依序餵給 input()，最後輸入 end，
  再比對 print 出來的每一行。提示文字「輸入 ID：」會先被拿掉再比對。

  每輸入一個 ID 印一行，結束後再印一行總數：
    第一次出現：X 已登記
    已經出現過：X 重複，已略過（逗號是全形「，」）
    最後一行　：共登記 N 個 ID（重複的不算，end 也不算）
"""
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("set_9.py")
PROMPT = "輸入 ID："


def execute(ids):
    """執行 set_9.py，依序輸入 ids 再輸入 end，回傳完整輸出（包含提示文字）。"""
    result = subprocess.run(
        [sys.executable, "-X", "utf8", str(PROGRAM)],
        input="\n".join([*ids, "end"]) + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


def run(ids):
    """回傳去掉提示文字後的輸出（一行一個元素）。"""
    return execute(ids).replace(PROMPT, "").splitlines()


# 每組：(依序輸入的 ID, 每個 ID 應該印的訊息, 最後一行)
CASES = {
    # 範例
    "example": (["a01", "b02", "a01"],
                ["a01 已登記", "b02 已登記", "a01 重複，已略過"],
                "共登記 2 個 ID"),
    # 全部不同
    "no_repeat": (["a01", "b02", "c03"],
                  ["a01 已登記", "b02 已登記", "c03 已登記"],
                  "共登記 3 個 ID"),
    # 同一個 ID 連續輸入 3 次：只登記一次，後面每次都要提醒
    "same_three_times": (["a01", "a01", "a01"],
                         ["a01 已登記", "a01 重複，已略過", "a01 重複，已略過"],
                         "共登記 1 個 ID"),
    # 重複之後再輸入新的：還是要能登記
    "new_after_repeat": (["a01", "a01", "b02", "b02", "c03"],
                         ["a01 已登記", "a01 重複，已略過", "b02 已登記",
                          "b02 重複，已略過", "c03 已登記"],
                         "共登記 3 個 ID"),
    # 一個 ID 是另一個的一部分：a1 和 a10 是不同的 ID
    "part_of_another": (["a10", "a1", "a"],
                        ["a10 已登記", "a1 已登記", "a 已登記"],
                        "共登記 3 個 ID"),
    # 只輸入一個
    "single": (["x99"], ["x99 已登記"], "共登記 1 個 ID"),
    # 一開始就輸入 end：沒有登記任何人
    "end_immediately": ([], [], "共登記 0 個 ID"),
}
params = pytest.mark.parametrize(
    "ids, messages, total", CASES.values(), ids=CASES.keys())


class TestPrompt:
    def test_prompt_every_time(self):
        out = execute(["a01", "b02"])
        assert out.startswith(PROMPT), "input() 的提示文字要是「輸入 ID：」"
        assert out.count(PROMPT) == 3, "輸入 a01、b02、end 共 3 次，每次都要有提示文字"


class TestMessages:
    """每輸入一個 ID，就印出對應的訊息。"""

    @params
    def test_messages(self, ids, messages, total):
        out = run(ids)
        assert out, "程式沒有印出任何東西"
        assert out[:-1] == messages


class TestTotal:
    """最後一行：共登記幾個 ID。"""

    @params
    def test_total(self, ids, messages, total):
        out = run(ids)
        assert out, "程式沒有印出任何東西"
        assert out[-1] == total


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, ids, messages, total):
        assert run(ids) == [*messages, total]
