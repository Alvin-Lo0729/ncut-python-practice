"""
集合 實作題 3. 簽到系統：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/set_test/test_set_3_spec.py -v
    pytest subject/final-test/set_test/test_set_3_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 set_3.py，把名字一個一個餵給 input()（最後一個是 end），
  再比對 print 出來的每一行。提示文字「請輸入名字：」會先被拿掉再比對。

  輸出分成兩部分：
    前面幾行：每輸入一個名字印一行（名字後面有一個半形空格），end 不印
    最後兩行：「已到 N 人」（N 前後各一個空格）與「未到：…」（全形冒號）

  TestOtherStudents 會偷偷把你程式裡 `students = {...}` 那一行換成別的名單
  再執行，檢查你的程式不是「看著答案寫死」。所以請保留 `students` 這個變數名稱。
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("set_3.py")
PROMPT = "請輸入名字："


def execute(names, students=None):
    """執行 set_3.py，依序輸入 names 再輸入 end，回傳原始輸出。"""
    source = PROGRAM.read_text(encoding="utf-8")
    if students is not None:
        tree = ast.parse(source)
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "students" for t in node.targets
            ):
                node.value = ast.parse(repr(students), mode="eval").body
                break
        else:
            pytest.fail("程式裡找不到 students = {...} 這一行，請保留變數名稱 students")
        source = ast.unparse(tree)
    try:
        result = subprocess.run(
            [sys.executable, "-c", source],
            input="\n".join([*names, "end"]) + "\n",
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=5,
        )
    except subprocess.TimeoutExpired:
        pytest.fail("程式跑超過 5 秒：是不是無窮迴圈？（迴圈裡有再問一次名字嗎？）")
    assert result.returncode == 0, (
        f"程式執行出錯（EOFError 代表輸入 end 後還在問名字）：\n{result.stderr}"
    )
    return result.stdout


def run(names, students=None):
    """執行程式，回傳去掉提示文字後的輸出（一行一個元素）。"""
    return execute(names, students).replace(PROMPT, "").splitlines()


# 每組：(依序輸入的名字, 每個名字印的那幾行, 最後兩行)
CASES = {
    # 範例
    "example": (["Amy", "Bob", "Amy", "Frank", "Cindy"],
                ["Amy 簽到成功", "Bob 簽到成功", "Amy 已經簽到過了",
                 "Frank 不在名單中", "Cindy 簽到成功"],
                ["已到 3 人", "未到：David Eva"]),
    # 一開始就輸入 end：沒有人簽到，而且 end 不能被當成名字
    "end_immediately": ([],
                        [],
                        ["已到 0 人", "未到：Amy Bob Cindy David Eva"]),
    # 全部到齊：印「未到：無」
    "all_present": (["Eva", "David", "Cindy", "Bob", "Amy"],
                    ["Eva 簽到成功", "David 簽到成功", "Cindy 簽到成功",
                     "Bob 簽到成功", "Amy 簽到成功"],
                    ["已到 5 人", "未到：無"]),
    # 不在名單的人輸入兩次：兩次都是「不在名單中」，也不能算進已到人數
    "stranger_twice": (["Frank", "Frank"],
                       ["Frank 不在名單中", "Frank 不在名單中"],
                       ["已到 0 人", "未到：Amy Bob Cindy David Eva"]),
    # 同一個人簽 3 次：只有第一次成功，人數只算 1
    "same_three_times": (["Bob", "Bob", "Bob"],
                         ["Bob 簽到成功", "Bob 已經簽到過了", "Bob 已經簽到過了"],
                         ["已到 1 人", "未到：Amy Cindy David Eva"]),
    # 大小寫要完全相同，amy 不是 Amy
    "case_sensitive": (["amy", "Amy"],
                       ["amy 不在名單中", "Amy 簽到成功"],
                       ["已到 1 人", "未到：Bob Cindy David Eva"]),
}
params = pytest.mark.parametrize("names, messages, summary", CASES.values(), ids=CASES.keys())


class TestPrompt:
    def test_prompt_text(self):
        assert execute([]).startswith(PROMPT), "input() 的提示文字要是「請輸入名字：」"

    def test_asks_every_time(self):
        # 2 個名字 + end，總共要問 3 次
        assert execute(["Amy", "Bob"]).count(PROMPT) == 3


class TestMessages:
    """前面幾行：每輸入一個名字印一行。"""

    @params
    def test_messages(self, names, messages, summary):
        assert run(names)[:-2] == messages


class TestSummary:
    """最後兩行：已到人數與未到名單。"""

    @params
    def test_present_count(self, names, messages, summary):
        assert run(names)[-2:-1] == summary[:1]

    @params
    def test_absent(self, names, messages, summary):
        assert run(names)[-1:] == summary[1:]


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, names, messages, summary):
        assert run(names) == messages + summary


class TestOtherStudents:
    """換一份名單也要對。"""

    OTHER = {"Zoe", "Dan"}

    def test_some_absent(self):
        assert run(["Dan", "Amy"], self.OTHER) == [
            "Dan 簽到成功", "Amy 不在名單中", "已到 1 人", "未到：Zoe"]

    def test_all_present(self):
        assert run(["Zoe", "Dan"], self.OTHER) == [
            "Zoe 簽到成功", "Dan 簽到成功", "已到 2 人", "未到：無"]
