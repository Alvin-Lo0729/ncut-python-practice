"""
字典 實作題 5. 購物車結帳：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/dict_test/test_dict_5_spec.py -v
    pytest subject/final-test/dict_test/test_dict_5_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 dict_5.py，把每一行輸入（品名、數量……最後是 end）餵給 input()，
  再比對 print 出來的每一行。兩種提示文字「請輸入品名：」「請輸入數量：」
  會先被拿掉再比對。

  TestOtherPrice 會偷偷把你程式裡 `price = {...}` 那一行換成別的價目表
  再執行，檢查你的程式不是「看著答案寫死」。所以請保留 `price` 這個變數名稱。
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("dict_5.py")
PROMPTS = ["請輸入品名：", "請輸入數量："]


def run(lines, price=None):
    """執行 dict_5.py，依序輸入每一行；給 price 時先把 price = {...} 換掉。"""
    source = PROGRAM.read_text(encoding="utf-8")
    if price is not None:
        tree = ast.parse(source)
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "price" for t in node.targets
            ):
                node.value = ast.parse(repr(price), mode="eval").body
                break
        else:
            pytest.fail("程式裡找不到 price = {...} 這一行，請保留變數名稱 price")
        source = ast.unparse(tree)
    result = subprocess.run(
        [sys.executable, "-c", source],
        input="\n".join(lines) + "\n",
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


# 每組：(輸入的每一行, 預期輸出)
CASES = {
    # 範例：apple 買兩次，數量相加變 3
    "example": (["apple", "2", "milk", "1", "apple", "1", "end"],
                ["apple x 3 = 90", "milk x 1 = 45", "總金額：135 元"]),
    # 一開始就 end：購物車是空的
    "empty": (["end"],
              ["購物車是空的"]),
    # 只買了沒賣的東西：印「沒有這個商品」，最後購物車還是空的
    "only_unknown": (["cake", "end"],
                     ["沒有這個商品", "購物車是空的"]),
    # 沒賣的東西「不能問數量」：cake 的下一行 milk 是品名，不是數量
    "unknown_no_qty": (["bread", "2", "cake", "milk", "3", "end"],
                       ["沒有這個商品", "bread x 2 = 70", "milk x 3 = 135", "總金額：205 元"]),
    # 依「第一次加入」的順序：milk 先加，加第二次也不會跑到後面
    "first_added_order": (["milk", "1", "apple", "1", "milk", "2", "end"],
                          ["milk x 3 = 135", "apple x 1 = 30", "總金額：165 元"]),
    # 大小寫不同就是沒賣：Apple 不是 apple
    "case_sensitive": (["Apple", "end"],
                       ["沒有這個商品", "購物車是空的"]),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


class TestPrompt:
    def test_prompts(self):
        result = subprocess.run(
            [sys.executable, str(PROGRAM)], input="apple\n2\nend\n",
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        assert result.stdout.startswith(PROMPTS[0] + PROMPTS[1] + PROMPTS[0]), \
            "問品名要顯示「請輸入品名：」，問數量要顯示「請輸入數量：」"


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, case):
        lines, expected = case
        assert run(lines) == expected


class TestTotal:
    """最後一行：「總金額：N 元」，或購物車是空的時印「購物車是空的」。"""

    @params
    def test_last_line(self, case):
        lines, expected = case
        out = run(lines)
        assert out, "沒有任何輸出"
        assert out[-1] == expected[-1]


class TestOtherPrice:
    """換一份價目表也要對。"""

    def test_other_price(self):
        # 只賣 tea；apple 在新價目表裡就沒賣了
        assert run(["tea", "4", "apple", "end"], {"tea": 25}) == [
            "沒有這個商品", "tea x 4 = 100", "總金額：100 元",
        ]
