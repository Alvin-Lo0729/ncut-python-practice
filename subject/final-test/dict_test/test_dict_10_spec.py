"""
字典 額外練習 5. 飲料價目表：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/dict_test/test_dict_10_spec.py -v
    pytest subject/final-test/dict_test/test_dict_10_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 dict_10.py，依序把品名、價格餵給 input()，再比對 print 出來的三行。
  提示文字「品名：」「新價格：」「新品價格：」會先被拿掉再比對。

  輸出固定三行：
    第 1 行：改價（品名：舊 -> 新）或新增（新增 品名）
    第 2 行：30 元以下的品項
    第 3 行：共 N 項，平均 X 元

  TestOtherMenu 會偷偷把你程式裡 `menu = {...}` 那一行換成別的價目表
  再執行，檢查你的程式不是「看著答案寫死」。所以請保留 `menu` 這個變數名稱。
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("dict_10.py")
PROMPTS = ["品名：", "新品價格：", "新價格："]


def execute(name, price, menu=None):
    """執行 dict_10.py，回傳原始 stdout；給 menu 時先把 menu = {...} 換掉。"""
    source = PROGRAM.read_text(encoding="utf-8")
    if menu is not None:
        tree = ast.parse(source)
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "menu" for t in node.targets
            ):
                node.value = ast.parse(repr(menu), mode="eval").body
                break
        else:
            pytest.fail("程式裡找不到 menu = {...} 這一行，請保留變數名稱 menu")
        source = ast.unparse(tree)
    result = subprocess.run(
        [sys.executable, "-c", source],
        input=f"{name}\n{price}\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


def run(name, price, menu=None):
    """去掉提示文字後的每一行輸出。"""
    out = execute(name, price, menu)
    for prompt in PROMPTS:
        out = out.replace(prompt, "")
    return out.splitlines()


# 每組：(品名, 價格, [第 1 行, 第 2 行, 第 3 行])
CASES = {
    # 範例：奶茶改成 40，(30 + 30 + 40) / 3 = 33.33… → 33.3
    "example": ("奶茶", "40",
                ["奶茶：45 -> 40", "30 元以下：紅茶 綠茶", "共 3 項，平均 33.3 元"]),
    # 改價後變便宜：奶茶也進 30 元以下，順序照價目表
    "update_to_cheap": ("奶茶", "25",
                        ["奶茶：45 -> 25", "30 元以下：紅茶 綠茶 奶茶", "共 3 項，平均 28.3 元"]),
    # 改價後變貴：紅茶要從 30 元以下消失
    "update_up": ("紅茶", "50",
                  ["紅茶：30 -> 50", "30 元以下：綠茶", "共 3 項，平均 41.7 元"]),
    # 剛好 30 算，31 不算
    "boundary_31": ("綠茶", "31",
                    ["綠茶：30 -> 31", "30 元以下：紅茶", "共 3 項，平均 35.3 元"]),
    # 價格沒變也照樣印
    "same_price": ("紅茶", "30",
                   ["紅茶：30 -> 30", "30 元以下：紅茶 綠茶", "共 3 項，平均 35.0 元"]),
    # 新增品項：變成 4 項，平均要跟著變
    "add_new": ("咖啡", "55",
                ["新增 咖啡", "30 元以下：紅茶 綠茶", "共 4 項，平均 40.0 元"]),
    # 新增便宜的品項：排在最後面
    "add_cheap": ("豆漿", "25",
                  ["新增 豆漿", "30 元以下：紅茶 綠茶 豆漿", "共 4 項，平均 32.5 元"]),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


def line(name, price, index):
    out = run(name, price)
    assert len(out) == 3, f"應該剛好印 3 行，實際印了 {len(out)} 行：{out}"
    return out[index]


class TestPrompt:
    def test_update_prompts(self):
        assert execute("奶茶", "40").startswith("品名：新價格：奶茶：45 -> 40\n"), \
            "已有的品項：提示文字要是「品名：」再「新價格：」"

    def test_add_prompts(self):
        assert execute("咖啡", "55").startswith("品名：新品價格：新增 咖啡\n"), \
            "新的品項：提示文字要是「品名：」再「新品價格：」"


class TestMessage:
    """第 1 行：改價或新增。"""

    @params
    def test_message(self, case):
        name, price, expected = case
        assert line(name, price, 0) == expected[0]


class TestCheap:
    """第 2 行：30 元以下的品項，照價目表順序。"""

    @params
    def test_cheap(self, case):
        name, price, expected = case
        assert line(name, price, 1) == expected[1]


class TestSummary:
    """第 3 行：共 N 項，平均 X 元。"""

    @params
    def test_summary(self, case):
        name, price, expected = case
        assert line(name, price, 2) == expected[2]


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, case):
        name, price, expected = case
        assert run(name, price) == expected


class TestOtherMenu:
    """換一份價目表也要對：品項數、平均都要問字典，不能寫死。"""

    def test_nothing_cheap(self):
        # 沒有 30 元以下的品項：只印「30 元以下：」
        assert run("拿鐵", "70", {"拿鐵": 60}) == [
            "拿鐵：60 -> 70", "30 元以下：", "共 1 項，平均 70.0 元",
        ]

    def test_add_to_other_menu(self):
        assert run("紅茶", "20", {"拿鐵": 60, "美式": 40}) == [
            "新增 紅茶", "30 元以下：紅茶", "共 3 項，平均 40.0 元",
        ]
