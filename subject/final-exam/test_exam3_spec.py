"""
期末考實作題三：飲料店點餐與會員折扣統計系統：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-exam/test_exam3_spec.py -v
    pytest subject/final-exam/test_exam3_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 exam3.py，把菜單和點餐紀錄餵給 input()，再比對 print 出來的結果。
  題目規定用空括號 input()，所以多印任何提示文字都會失敗。

  輸出：
    第 1 行：總實收營收: T
    第 2 行：無效點餐筆數: Z
    第 3 行：最熱銷品項: 品項名稱 杯數（沒有有效點餐就印 無）
    第 4 行：會員消費排行:
    第 5 行起：會員姓名 實付金額（沒有有效點餐就印 None）

  t1 ~ t5 對應題目的配分項目；測資是照配分說明自己設計的，不是老師的原始測資。
"""
import os
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("exam3.py")


def execute(menu, orders):
    """執行 exam3.py，回傳原始 stdout。"""
    result = subprocess.run(
        [sys.executable, str(PROGRAM)],
        input="\n".join([str(len(menu)), *menu, str(len(orders)), *orders]) + "\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


# 每組：(菜單, 點餐紀錄, 總實收營收, 無效筆數, 最熱銷品項, 會員消費排行)
CASES = {
    # t1：題目範例
    "t1_example": (
        ["Tea 30", "MilkTea 50", "Coffee 60"],
        ["Amy Tea 2", "Bob MilkTea 4", "Amy Coffee 8",
         "Cindy Tea 3", "Bob Juice 1", "Cindy MilkTea 2"],
        876, 1, "Coffee 8",
        ["Amy 486", "Bob 200", "Cindy 190"],
    ),
    # t2：剛好 500 打折、499 不打折；Cindy 是兩筆加起來才滿 500
    "t2_exactly_500": (
        ["Tea 50", "Coffee 100", "Cake 499"],
        ["Cindy Tea 4", "Amy Coffee 5", "Bob Cake 1", "Cindy Coffee 3"],
        1399, 0, "Coffee 8",
        ["Bob 499", "Amy 450", "Cindy 450"],
    ),
    # t2：折扣後有小數，無條件捨去（555 -> 499.5 -> 499，505 -> 454.5 -> 454）
    "t2_round_down": (
        ["Tea 5", "Coffee 111"],
        ["Bob Tea 101", "Amy Coffee 5"],
        953, 0, "Tea 101",
        ["Amy 499", "Bob 454"],
    ),
    # t3：Tea 和 Coffee 都是 5 杯，Zoe 和 Amy 都是 100 元
    "t3_tie": (
        ["Tea 20", "Milk 30", "Coffee 20"],
        ["Zoe Tea 5", "Amy Coffee 5", "Bob Milk 4"],
        320, 0, "Coffee 5",
        ["Bob 120", "Amy 100", "Zoe 100"],
    ),
    # t3：Bob 原價 500、Amy 原價 450，折扣後都是 450，要比「實付」金額
    "t3_tie_after_discount": (
        ["Tea 50"],
        ["Bob Tea 10", "Amy Tea 9"],
        900, 0, "Tea 19",
        ["Amy 450", "Bob 450"],
    ),
    # 排行要列出所有會員，不是只列前三名
    "five_members": (
        ["Tea 10"],
        ["Dan Tea 1", "Amy Tea 4", "Eve Tea 2", "Bob Tea 3", "Cat Tea 2"],
        120, 0, "Tea 12",
        ["Amy 40", "Bob 30", "Cat 20", "Eve 20", "Dan 10"],
    ),
    # t4：Amy 只點了菜單沒有的品項，不能上排行；tea 和 Tea 大小寫不同，算無效
    "t4_invalid_items": (
        ["Tea 30", "Coffee 60"],
        ["Amy Juice 99", "Bob Tea 2", "Bob Cola 1", "Cindy Coffee 1", "Cindy tea 5"],
        120, 3, "Tea 2",
        ["Bob 60", "Cindy 60"],
    ),
    # t5：全部都不在菜單上
    "t5_all_invalid": (
        ["Tea 30", "Coffee 60"],
        ["Amy Juice 2", "Bob Cola 1", "Amy Water 3"],
        0, 3, "無",
        ["None"],
    ),
    # 題目規定 N >= 1、M >= 1，所以最小的輸入也要能跑
    "one_order": (
        ["Tea 30"],
        ["Amy Tea 1"],
        30, 0, "Tea 1",
        ["Amy 30"],
    ),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


def lines(case):
    out = execute(case[0], case[1]).splitlines()
    expected = 4 + len(case[5])
    assert len(out) == expected, f"應該剛好印 {expected} 行，實際印了 {len(out)} 行：{out}"
    return out


class TestRevenue:
    """第 1 行：所有會員折扣後實付金額的總和。"""

    @params
    def test_revenue(self, case):
        assert lines(case)[0] == f"總實收營收: {case[2]}"


class TestInvalidCount:
    """第 2 行：品項不在菜單上的點餐筆數。"""

    @params
    def test_invalid_count(self, case):
        assert lines(case)[1] == f"無效點餐筆數: {case[3]}"


class TestBestSeller:
    """第 3 行：杯數最多的品項，同杯數取名稱較前面的。"""

    @params
    def test_best_seller(self, case):
        assert lines(case)[2] == f"最熱銷品項: {case[4]}"


class TestRanking:
    """第 4 行起：依實付金額由高到低，同金額依姓名排序。"""

    @params
    def test_ranking(self, case):
        assert lines(case)[3:] == ["會員消費排行:", *case[5]]


class TestWholeOutput:
    """整體輸出一字不差，包含最後一行的換行。"""

    @params
    def test_exact_output(self, case):
        menu, orders, revenue, invalid, best, ranking = case
        assert execute(menu, orders) == "\n".join(
            [f"總實收營收: {revenue}", f"無效點餐筆數: {invalid}",
             f"最熱銷品項: {best}", "會員消費排行:", *ranking]
        ) + "\n"
