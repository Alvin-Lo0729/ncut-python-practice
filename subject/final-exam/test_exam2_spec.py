"""
期末考實作題二：班級三科成績分析與前三名統計：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-exam/test_exam2_spec.py -v
    pytest subject/final-exam/test_exam2_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 exam2.py，把人數和每位學生的資料餵給 input()，再比對 print 出來的結果。
  題目規定用空括號 input()，所以多印任何提示文字都會失敗。

  輸出：
    第 1 行：各科平均: 國文 X.XX 英文 Y.YY 數學 Z.ZZ
    第 2 行：不及格名單: ...（沒有就印 None）
    第 3 行：前三名:
    第 4 行起：名次. 學號 姓名 個人平均（最多 3 行）

  t1 ~ t5 對應題目的配分項目；測資是照配分說明自己設計的，不是老師的原始測資。
"""
import os
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("exam2.py")


def execute(students):
    """執行 exam2.py，回傳原始 stdout。"""
    result = subprocess.run(
        [sys.executable, str(PROGRAM)],
        input="\n".join([str(len(students)), *students]) + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


# 每組：(學生資料, 各科平均, 不及格名單, 前三名)
CASES = {
    # t1：題目範例
    "t1_example": (
        ["S103 Amy 90 85 95", "S101 Bob 70 55 80", "S105 Cara 60 65 70",
         "S102 Dan 88 92 84", "S104 Eve 50 75 66"],
        "國文 71.60 英文 74.40 數學 79.00",
        "S101(Bob) S104(Eve)",
        ["1. S103 Amy 90.00", "2. S102 Dan 88.00", "3. S101 Bob 68.33"],
    ),
    # t2：剛好 60 分算及格，59 分不及格
    "t2_exactly_60": (
        ["S104 Ann 60 60 60", "S102 Ben 59 100 100",
         "S103 Cat 100 60 90", "S101 Dan 90 90 59"],
        "國文 77.25 英文 77.50 數學 77.25",
        "S101(Dan) S102(Ben)",
        ["1. S102 Ben 86.33", "2. S103 Cat 83.33", "3. S101 Dan 79.67"],
    ),
    # t3：三個人都是 80.00，學號小的在前，S105 擠不進前三名
    "t3_tie_cut_off": (
        ["S105 Amy 80 80 80", "S103 Leo 90 90 60",
         "S101 Zoe 70 80 90", "S102 Max 100 100 100"],
        "國文 85.00 英文 87.50 數學 82.50",
        "None",
        ["1. S102 Max 100.00", "2. S101 Zoe 80.00", "3. S103 Leo 80.00"],
    ),
    # t3：第一名同分
    "t3_tie_first": (
        ["S203 Amy 90 90 90", "S202 Bob 50 60 70", "S201 Tom 100 80 90"],
        "國文 80.00 英文 76.67 數學 83.33",
        "S202(Bob)",
        ["1. S201 Tom 90.00", "2. S203 Amy 90.00", "3. S202 Bob 60.00"],
    ),
    # t4：全班都及格，印 None
    "t4_no_fail": (
        ["S103 Amy 100 90 80", "S101 Bob 60 60 60", "S102 Cat 75 88 95"],
        "國文 78.33 英文 79.33 數學 78.33",
        "None",
        ["1. S103 Amy 90.00", "2. S102 Cat 86.00", "3. S101 Bob 60.00"],
    ),
    # t5：只有 2 位學生，而且都不及格；Bob 兩科不及格也只列一次
    "t5_two_students": (
        ["S102 Amy 50 70 80", "S101 Bob 90 40 32"],
        "國文 70.00 英文 55.00 數學 56.00",
        "S101(Bob) S102(Amy)",
        ["1. S102 Amy 66.67", "2. S101 Bob 54.00"],
    ),
    # 題目規定 N >= 1，所以只有 1 位學生也要能跑
    "one_student": (
        ["S101 Amy 0 100 59"],
        "國文 0.00 英文 100.00 數學 59.00",
        "S101(Amy)",
        ["1. S101 Amy 53.00"],
    ),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


def lines(case):
    out = execute(case[0]).splitlines()
    expected = 3 + len(case[3])
    assert len(out) == expected, f"應該剛好印 {expected} 行，實際印了 {len(out)} 行：{out}"
    return out


class TestSubjectAverage:
    """第 1 行：各科的全班平均。"""

    @params
    def test_subject_average(self, case):
        assert lines(case)[0] == f"各科平均: {case[1]}"


class TestFailed:
    """第 2 行：至少一科不及格的學生，依學號排序。"""

    @params
    def test_failed(self, case):
        assert lines(case)[1] == f"不及格名單: {case[2]}"


class TestTopThree:
    """第 3 行起：前三名，同分依學號排序。"""

    @params
    def test_top_three(self, case):
        assert lines(case)[2:] == ["前三名:", *case[3]]


class TestWholeOutput:
    """整體輸出一字不差，包含最後一行的換行。"""

    @params
    def test_exact_output(self, case):
        students, average, failed, top = case
        assert execute(students) == "\n".join(
            [f"各科平均: {average}", f"不及格名單: {failed}", "前三名:", *top]
        ) + "\n"
