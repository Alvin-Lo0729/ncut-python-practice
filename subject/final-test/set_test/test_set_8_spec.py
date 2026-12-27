"""
集合 額外練習 3. 共同好友與推薦：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/set_test/test_set_8_spec.py -v
    pytest subject/final-test/set_test/test_set_8_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 set_8.py，把兩行好友名單餵給 input()，再比對 print 出來的每一行。
  提示文字「小明的好友：」「小華的好友：」會先被拿掉再比對。

  輸出固定 3 行（冒號、括號都是全形，「2 人」中間有一個半形空格，名字之間一個空格）：
    第 1 行：共同好友（N 人）：…
    第 2 行：可以推薦給小明：…（小華有、小明沒有）
    第 3 行：可以推薦給小華：…（小明有、小華沒有）
  名字都依字母順序；沒有人時，冒號後面印「無」。
"""
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("set_8.py")
PROMPT_MING = "小明的好友："
PROMPT_HUA = "小華的好友："


def execute(ming, hua):
    """執行 set_8.py，依序輸入兩人的名單，回傳完整輸出（包含提示文字）。"""
    result = subprocess.run(
        [sys.executable, "-X", "utf8", str(PROGRAM)],
        input=f"{ming}\n{hua}\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


def run(ming, hua):
    """回傳去掉提示文字後的輸出（一行一個元素）。"""
    out = execute(ming, hua)
    return out.replace(PROMPT_MING, "").replace(PROMPT_HUA, "").splitlines()


# 每組：(小明的好友, 小華的好友, 應該印出的 3 行)
CASES = {
    # 範例
    "example": ("Amy Bob Cat", "Bob Dan Cat Eva",
                ["共同好友（2 人）：Bob Cat",
                 "可以推薦給小明：Dan Eva", "可以推薦給小華：Amy"]),
    # 沒有共同好友：人數 0，名單印「無」
    "no_common": ("Amy Bob", "Cat Dan",
                  ["共同好友（0 人）：無",
                   "可以推薦給小明：Cat Dan", "可以推薦給小華：Amy Bob"]),
    # 好友完全相同（順序不同）：兩邊都沒有人可以推薦
    "same_friends": ("Amy Bob", "Bob Amy",
                     ["共同好友（2 人）：Amy Bob",
                      "可以推薦給小明：無", "可以推薦給小華：無"]),
    # 小明的好友小華全都有：只有小華那行是「無」
    "ming_is_subset": ("Bob", "Amy Bob Cat",
                       ["共同好友（1 人）：Bob",
                        "可以推薦給小明：Amy Cat", "可以推薦給小華：無"]),
    # 反過來：只有小明那行是「無」
    "hua_is_subset": ("Amy Bob Cat", "Bob",
                      ["共同好友（1 人）：Bob",
                       "可以推薦給小明：無", "可以推薦給小華：Amy Cat"]),
    # 輸入順序是亂的：三行都要依字母順序
    "sorted": ("Zoe Eva Ken Bob Leo", "Tom Leo Ian Bob Dan Zoe",
               ["共同好友（3 人）：Bob Leo Zoe",
                "可以推薦給小明：Dan Ian Tom", "可以推薦給小華：Eva Ken"]),
    # 名字重複輸入：只算一個人
    "repeated_names": ("Amy Amy Bob", "Bob Bob Cat",
                       ["共同好友（1 人）：Bob",
                        "可以推薦給小明：Cat", "可以推薦給小華：Amy"]),
}
params = pytest.mark.parametrize(
    "ming, hua, expected", CASES.values(), ids=CASES.keys())


def line(out, number):
    """拿第 number 行（從 1 開始數）；行數不夠時給看得懂的失敗訊息。"""
    assert len(out) >= number, f"應該要有第 {number} 行，但程式只印了 {len(out)} 行：{out}"
    return out[number - 1]


class TestPrompt:
    def test_prompt_text(self):
        assert execute("Amy", "Bob").startswith(PROMPT_MING + PROMPT_HUA), \
            "提示文字要依序是「小明的好友：」和「小華的好友：」"


class TestCommon:
    """第 1 行：共同好友與人數。"""

    @params
    def test_common(self, ming, hua, expected):
        assert line(run(ming, hua), 1) == expected[0]


class TestRecommendToMing:
    """第 2 行：小華有、小明沒有的人。"""

    @params
    def test_recommend_to_ming(self, ming, hua, expected):
        assert line(run(ming, hua), 2) == expected[1]


class TestRecommendToHua:
    """第 3 行：小明有、小華沒有的人。"""

    @params
    def test_recommend_to_hua(self, ming, hua, expected):
        assert line(run(ming, hua), 3) == expected[2]


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, ming, hua, expected):
        assert run(ming, hua) == expected
