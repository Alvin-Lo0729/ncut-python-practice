"""
字典 額外練習 3. 成績登記：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/dict_test/test_dict_8_spec.py -v
    pytest subject/final-test/dict_test/test_dict_8_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 dict_8.py，把每一行輸入（「姓名 分數」……最後是 end）餵給 input()，
  再比對 print 出來的三行。提示文字「姓名 分數：」會先被拿掉再比對。

  輸出固定三行：
    第 1 行：平均
    第 2 行：最高分
    第 3 行：及格名單
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("dict_8.py")
PROMPT = "姓名 分數："


def execute(lines):
    """執行 dict_8.py，依序輸入每一行，回傳原始 stdout。"""
    result = subprocess.run(
        [sys.executable, str(PROGRAM)],
        input="\n".join(lines) + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


def run(lines):
    """去掉提示文字後的每一行輸出。"""
    return execute(lines).replace(PROMPT, "").splitlines()


# 每組：(輸入的每一行, [平均, 最高分, 及格])
CASES = {
    # 範例：226 / 3 = 75.666... → 75.7
    "example": (["Amy 80", "Ben 55", "Cat 92", "end"],
                ["平均：75.7", "最高分：Cat 92", "及格：Amy Cat"]),
    # 輸入順序不是字母順序：及格名單要排序
    "sorted_pass": (["Zed 70", "Amy 90", "Kim 65", "end"],
                    ["平均：75.0", "最高分：Amy 90", "及格：Amy Kim Zed"]),
    # 最高分平手：取先輸入的 Ben，不是字母排前面的 Amy
    "tie_top_first": (["Ben 90", "Amy 90", "Cat 50", "end"],
                      ["平均：76.7", "最高分：Ben 90", "及格：Amy Ben"]),
    # 剛好 60 分算及格，59 不算
    "boundary_60": (["Amy 60", "Ben 59", "end"],
                    ["平均：59.5", "最高分：Amy 60", "及格：Amy"]),
    # 沒有人及格：及格後面什麼都沒有
    "nobody_pass": (["Amy 30", "Ben 40", "end"],
                    ["平均：35.0", "最高分：Ben 40", "及格："]),
    # Amy 輸入兩次：以後面的 90 為準，字典裡只有 2 個人
    "overwrite": (["Amy 50", "Ben 70", "Amy 90", "end"],
                  ["平均：80.0", "最高分：Amy 90", "及格：Amy Ben"]),
    # 只有一個人
    "single": (["Amy 100", "end"],
               ["平均：100.0", "最高分：Amy 100", "及格：Amy"]),
    # 全部 0 分：最高分的起始值如果是 0，用 > 比會一個都選不到
    "all_zero": (["Amy 0", "Ben 0", "end"],
                 ["平均：0.0", "最高分：Amy 0", "及格："]),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


def line(lines, index):
    out = run(lines)
    assert len(out) == 3, f"應該剛好印 3 行，實際印了 {len(out)} 行：{out}"
    return out[index]


class TestPrompt:
    def test_prompt_text(self):
        assert execute(["Amy 80", "end"]).startswith(PROMPT * 2), \
            "每次 input() 的提示文字要是「姓名 分數：」"


class TestAverage:
    """第 1 行：平均，小數 1 位。"""

    @params
    def test_average(self, case):
        lines, expected = case
        assert line(lines, 0) == expected[0]


class TestTop:
    """第 2 行：最高分的人和分數，平手取先輸入的。"""

    @params
    def test_top(self, case):
        lines, expected = case
        assert line(lines, 1) == expected[1]


class TestPassed:
    """第 3 行：及格名單，依字母排序。"""

    @params
    def test_passed(self, case):
        lines, expected = case
        assert line(lines, 2) == expected[2]


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, case):
        lines, expected = case
        assert run(lines) == expected


class TestUsesWhile:
    """題目指定用 while 反覆輸入。"""

    def test_uses_while(self):
        tree = ast.parse(PROGRAM.read_text(encoding="utf-8"))
        assert any(isinstance(n, ast.While) for n in ast.walk(tree)), \
            "題目要求用 while 迴圈反覆輸入"
