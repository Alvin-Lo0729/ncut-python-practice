"""
集合 額外練習 5. 複選題批改：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/set_test/test_set_10_spec.py -v
    pytest subject/final-test/set_test/test_set_10_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 set_10.py，把一行答案餵給 input()，再比對 print 出來的每一行。
  提示文字「你的答案：」會先被拿掉再比對。

  輸出（冒號、驚嘆號都是全形，選項之間一個空格，大寫、依字母順序）：
    第 1 行：選對：…
    第 2 行：選錯：…
    第 3 行：漏選：…          前三行沒有選項時，冒號後面印「無」
    第 4 行：全對！           只有和正確答案完全相同時才印

  TestOtherAnswer 會偷偷把你程式裡 `answer = {...}` 換成別的正確答案
  再執行，檢查你的程式不是「看著答案寫死」。所以請保留 `answer` 這個變數名稱。
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("set_10.py")
PROMPT = "你的答案："


def execute(picked, answer=None):
    """執行 set_10.py，輸入 picked，回傳完整輸出（包含提示文字）。"""
    source = PROGRAM.read_text(encoding="utf-8")
    if answer is not None:
        tree = ast.parse(source)
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "answer" for t in node.targets
            ):
                node.value = ast.parse(repr(answer), mode="eval").body
                break
        else:
            pytest.fail("程式裡找不到 answer = {...} 這一行，請保留變數名稱 answer")
        source = ast.unparse(tree)
    result = subprocess.run(
        [sys.executable, "-X", "utf8", "-c", source],
        input=picked + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


def run(picked, answer=None):
    """回傳去掉提示文字後的輸出（一行一個元素）。"""
    return execute(picked, answer).replace(PROMPT, "").splitlines()


# 每組：(學生的答案, 應該印出的每一行)；正確答案是 A C D
CASES = {
    # 範例：有對、有錯、有漏
    "example": ("a c b", ["選對：A C", "選錯：B", "漏選：D"]),
    # 完全正確：多印第 4 行
    "all_correct": ("A C D", ["選對：A C D", "選錯：無", "漏選：無", "全對！"]),
    # 順序不同、有大有小：還是全對
    "correct_any_order": ("d A c", ["選對：A C D", "選錯：無", "漏選：無", "全對！"]),
    # 同一個選項寫兩次：只算一個
    "repeated": ("a A c d", ["選對：A C D", "選錯：無", "漏選：無", "全對！"]),
    # 全部選對但多選了一個：不能印「全對！」
    "one_extra": ("a b c d", ["選對：A C D", "選錯：B", "漏選：無"]),
    # 沒有選錯但漏選：也不能印「全對！」
    "one_missing": ("c a", ["選對：A C", "選錯：無", "漏選：D"]),
    # 全部選錯：選對那行是「無」，順序要重新排過
    "all_wrong": ("e b", ["選對：無", "選錯：B E", "漏選：A C D"]),
}
params = pytest.mark.parametrize("picked, expected", CASES.values(), ids=CASES.keys())


def line(out, number):
    """拿第 number 行（從 1 開始數）；行數不夠時給看得懂的失敗訊息。"""
    assert len(out) >= number, f"應該要有第 {number} 行，但程式只印了 {len(out)} 行：{out}"
    return out[number - 1]


class TestPrompt:
    def test_prompt_text(self):
        assert execute("a").startswith(PROMPT), "input() 的提示文字要是「你的答案：」"


class TestRight:
    """第 1 行：選對的選項。"""

    @params
    def test_right(self, picked, expected):
        assert line(run(picked), 1) == expected[0]


class TestWrong:
    """第 2 行：選錯的選項（選了，但不是正確答案）。"""

    @params
    def test_wrong(self, picked, expected):
        assert line(run(picked), 2) == expected[1]


class TestMissed:
    """第 3 行：漏選的選項（是正確答案，但沒選）。"""

    @params
    def test_missed(self, picked, expected):
        assert line(run(picked), 3) == expected[2]


class TestWholeOutput:
    """整體輸出完全正確：「全對！」該印才印，也沒有多印其他東西。"""

    @params
    def test_exact_output(self, picked, expected):
        assert run(picked) == expected


class TestOtherAnswer:
    """把正確答案換成 B E，程式也要能批改。"""

    def test_partly_correct(self):
        assert run("a b", {"B", "E"}) == ["選對：B", "選錯：A", "漏選：E"]

    def test_all_correct(self):
        assert run("e b", {"B", "E"}) == ["選對：B E", "選錯：無", "漏選：無", "全對！"]
