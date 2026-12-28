"""
期末考實作題一：活動報名、簽到與 VIP 名單比對：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-exam/test_exam1_spec.py -v
    pytest subject/final-exam/test_exam1_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 exam1.py，把三行名單餵給 input()，再比對 print 出來的四行。
  題目規定用空括號 input()，所以多印任何提示文字都會失敗。

  輸出固定四行：
    第 1 行：已報到人數: X
    第 2 行：未報到名單: ...（沒有就印 None）
    第 3 行：未報名異常名單: ...（沒有就印 None）
    第 4 行：已到場VIP人數: Y

  t1 ~ t5 對應題目的配分項目；測資是照配分說明自己設計的，不是老師的原始測資。
"""
import os
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("exam1.py")


def execute(registered, signed, vip):
    """執行 exam1.py，回傳原始 stdout。"""
    result = subprocess.run(
        [sys.executable, str(PROGRAM)],
        input=f"{registered}\n{signed}\n{vip}\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


# 每組：(報名, 簽到, VIP, [已報到人數, 未報到名單, 未報名異常名單, 已到場VIP人數])
CASES = {
    # t1：題目範例
    "t1_example": ("A01 A02 A03 A04 A05", "A01 A03 A05 A06", "A01 A05 A07",
                   ["3", "A02 A04", "A06", "2"]),
    # t1：輸入沒照順序，名單要排序後再印
    "t1_unsorted": ("C03 A02 B01 A01", "D09 B01 D02", "B01",
                    ["1", "A01 A02 C03", "D02 D09", "1"]),
    # t2：三份名單都有重複，同一人只能算一次
    "t2_duplicates": ("A01 A01 A02 A03 A03", "A01 A01 A03 A09 A09", "A01 A01 A03 A03",
                      ["2", "A02", "A09", "2"]),
    # t3：全部簽到，也沒有未報名的人，兩份名單都印 None
    "t3_all_present": ("A01 A02 A03", "A03 A02 A01", "A02",
                       ["3", "None", "None", "1"]),
    # t4：空白行 = 空名單
    "t4_no_registered": ("", "A02 A01", "A01",
                         ["0", "None", "A01 A02", "0"]),
    "t4_no_signed": ("A02 A01", "", "A01",
                     ["0", "A01 A02", "None", "0"]),
    "t4_no_vip": ("A01 A02", "A01", "",
                  ["1", "A02", "None", "0"]),
    "t4_all_empty": ("", "", "",
                     ["0", "None", "None", "0"]),
    # t5：A02 是 VIP、有報名但沒簽到，不算到場
    "t5_vip_not_signed": ("A01 A02", "A01", "A01 A02",
                          ["1", "A02", "None", "1"]),
    # t5：A03 是 VIP、有簽到但沒報名，也不算
    "t5_vip_not_registered": ("A01", "A01 A03", "A01 A03",
                              ["1", "None", "A03", "1"]),
    # t5：兩種情況同時出現，只有 A01 三份名單都有
    "t5_vip_both": ("A01 A02", "A01 A03", "A01 A02 A03",
                    ["1", "A02", "A03", "1"]),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


def line(case, index):
    out = execute(*case[:3]).splitlines()
    assert len(out) == 4, f"應該剛好印 4 行，實際印了 {len(out)} 行：{out}"
    return out[index]


class TestCheckedIn:
    """第 1 行：有報名而且有簽到的人數。"""

    @params
    def test_checked_in(self, case):
        assert line(case, 0) == f"已報到人數: {case[3][0]}"


class TestAbsent:
    """第 2 行：有報名但沒有簽到。"""

    @params
    def test_absent(self, case):
        assert line(case, 1) == f"未報到名單: {case[3][1]}"


class TestUnregistered:
    """第 3 行：有簽到但沒有報名。"""

    @params
    def test_unregistered(self, case):
        assert line(case, 2) == f"未報名異常名單: {case[3][2]}"


class TestVip:
    """第 4 行：同時出現在三份名單的人數。"""

    @params
    def test_vip(self, case):
        assert line(case, 3) == f"已到場VIP人數: {case[3][3]}"


class TestWholeOutput:
    """整體輸出一字不差，包含最後一行的換行。"""

    @params
    def test_exact_output(self, case):
        checked_in, absent, unregistered, vip = case[3]
        assert execute(*case[:3]) == (
            f"已報到人數: {checked_in}\n"
            f"未報到名單: {absent}\n"
            f"未報名異常名單: {unregistered}\n"
            f"已到場VIP人數: {vip}\n"
        )
