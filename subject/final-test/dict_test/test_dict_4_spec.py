"""
字典 實作題 4. 成績篩選（巢狀字典）：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/dict_test/test_dict_4_spec.py -v
    pytest subject/final-test/dict_test/test_dict_4_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 dict_4.py，把門檻餵給 input()，再比對 print 出來的每一行。
  提示文字「請輸入平均門檻：」會先被拿掉再比對。

  TestOtherGrades 會偷偷把你程式裡 `grades = {...}` 那一行換成別的資料
  再執行，檢查你的程式不是「看著答案寫死」。所以請保留 `grades` 這個變數名稱。

  原本的資料：Amy 平均 80.0、Bob 57.666…、Cindy 90.0、David 60.0
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("dict_4.py")
PROMPT = "請輸入平均門檻："


def run(limit, grades=None):
    """執行 dict_4.py，輸入門檻；給 grades 時先把 grades = {...} 換掉。"""
    source = PROGRAM.read_text(encoding="utf-8")
    if grades is not None:
        tree = ast.parse(source)
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "grades" for t in node.targets
            ):
                node.value = ast.parse(repr(grades), mode="eval").body
                break
        else:
            pytest.fail("程式裡找不到 grades = {...} 這一行，請保留變數名稱 grades")
        source = ast.unparse(tree)
    result = subprocess.run(
        [sys.executable, "-c", source],
        input=f"{limit}\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout.replace(PROMPT, "").splitlines()


# 每組：(門檻, 預期輸出)
CASES = {
    # 範例
    "example_75": (75, ["Amy 80.0", "Cindy 90.0", "符合人數：2"]),
    # 剛好等於門檻也算：David 平均剛好 60.0（>= 不是 >）
    "equal_60": (60, ["Amy 80.0", "Cindy 90.0", "David 60.0", "符合人數：3"]),
    # 門檻 61：David 60.0 就不符合了
    "above_61": (61, ["Amy 80.0", "Cindy 90.0", "符合人數：2"]),
    # 門檻 0：全部符合；Bob 57.666… 要印成 57.7（小數 1 位，四捨五入）
    "all_0": (0, ["Amy 80.0", "Bob 57.7", "Cindy 90.0", "David 60.0", "符合人數：4"]),
    # 只有一個人符合
    "only_one_90": (90, ["Cindy 90.0", "符合人數：1"]),
    # 沒有人符合：只印一行「沒有人符合」，不要印「符合人數：0」
    "nobody_91": (91, ["沒有人符合"]),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


class TestPrompt:
    def test_prompt_text(self):
        result = subprocess.run(
            [sys.executable, str(PROGRAM)], input="75\n",
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        assert result.stdout.startswith(PROMPT), "input() 的提示文字要是「請輸入平均門檻：」"


class TestPassedList:
    """前面幾行：符合的人「姓名 平均」，依字典順序，平均印小數 1 位。"""

    @params
    def test_passed_lines(self, case):
        limit, expected = case
        assert run(limit)[:-1] == expected[:-1]


class TestSummary:
    """最後一行：「符合人數：N」，沒有人符合則印「沒有人符合」。"""

    @params
    def test_summary_line(self, case):
        limit, expected = case
        out = run(limit)
        assert out, "沒有任何輸出"
        assert out[-1] == expected[-1]


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, case):
        limit, expected = case
        assert run(limit) == expected


class TestOtherGrades:
    """換一份成績也要對：每個人的科目數不一定是 3 科。"""

    OTHER = {"Eva": [100], "Fay": [70, 71], "Gus": [69, 70]}

    def test_different_number_of_scores(self):
        # Eva 只有 1 科、Fay 和 Gus 2 科：平均要用 len(scores)，不能寫死除以 3
        # Gus 平均 69.5，沒到 70
        assert run(70, self.OTHER) == ["Eva 100.0", "Fay 70.5", "符合人數：2"]

    def test_other_nobody(self):
        assert run(101, self.OTHER) == ["沒有人符合"]
