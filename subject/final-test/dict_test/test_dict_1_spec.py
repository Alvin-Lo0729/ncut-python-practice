"""
字典 實作題 1. 查詢成績：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/dict_test/test_dict_1_spec.py -v
    pytest subject/final-test/dict_test/test_dict_1_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 dict_1.py，把姓名餵給 input()，再比對 print 出來的每一行。
  提示文字「請輸入姓名：」會先被拿掉再比對。

  TestOtherScores 會偷偷把你程式裡 `scores = {...}` 那一行換成別的資料
  再執行，檢查你的程式不是「看著答案寫死」。所以請保留 `scores` 這個變數名稱。
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("dict_1.py")
PROMPT = "請輸入姓名："


def run(name, scores=None):
    """執行 dict_1.py，輸入 name；給 scores 時先把 scores = {...} 換掉。"""
    source = PROGRAM.read_text(encoding="utf-8")
    if scores is not None:
        tree = ast.parse(source)
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "scores" for t in node.targets
            ):
                node.value = ast.parse(repr(scores), mode="eval").body
                break
        else:
            pytest.fail("程式裡找不到 scores = {...} 這一行，請保留變數名稱 scores")
        source = ast.unparse(tree)
    result = subprocess.run(
        [sys.executable, "-c", source],
        input=name + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯（是不是 KeyError？）：\n{result.stderr}"
    return result.stdout.replace(PROMPT, "").splitlines()


class TestPrompt:
    def test_prompt_text(self):
        result = subprocess.run(
            [sys.executable, str(PROGRAM)], input="Amy\n",
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        assert result.stdout.startswith(PROMPT), "input() 的提示文字要是「請輸入姓名：」"


class TestFound:
    """查得到：印「姓名 的成績：分數」（「的」前面有一個空格）。"""

    @pytest.mark.parametrize("name, score", [("Amy", 80), ("Bob", 95), ("Cindy", 70)],
                             ids=["Amy", "Bob", "Cindy"])
    def test_found(self, name, score):
        assert run(name) == [f"{name} 的成績：{score}"]


class TestNotFound:
    """查不到：印「查無此人」，而且不能出現 KeyError。"""

    def test_unknown_name(self):
        assert run("Zoe") == ["查無此人"]

    def test_case_sensitive(self):
        # key 的大小寫要完全相同，amy 不是 Amy
        assert run("amy") == ["查無此人"]

    def test_empty_input(self):
        # 什麼都沒打就按 Enter
        assert run("") == ["查無此人"]


class TestOtherScores:
    """換一份成績也要對。"""

    OTHER = {"Dan": 0, "Eva": 100}

    def test_zero_score_is_still_found(self):
        # 分數是 0 也是「查得到」！
        # 如果用 if scores.get(name): 判斷，0 會被當成 False，誤判成查無此人
        assert run("Dan", self.OTHER) == ["Dan 的成績：0"]

    def test_other_found(self):
        assert run("Eva", self.OTHER) == ["Eva 的成績：100"]

    def test_original_name_gone(self):
        # 換掉之後原本的 Amy 就查不到了
        assert run("Amy", self.OTHER) == ["查無此人"]
