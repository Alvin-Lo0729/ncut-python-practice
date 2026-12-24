"""
字典 實作題 3. 通訊錄新增與修改：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/dict_test/test_dict_3_spec.py -v
    pytest subject/final-test/dict_test/test_dict_3_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 dict_3.py，依序把姓名、電話餵給 input()，
  再比對 print 出來的每一行。兩個提示文字「請輸入姓名：」「請輸入電話：」
  會先被拿掉再比對。

  輸出分成兩部分：
    第 1 行：結果訊息（已更新／已新增／電話格式錯誤）
    之後：通訊錄每一筆「姓名: 電話」，最後一行「共 N 筆」
"""
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("dict_3.py")
PROMPTS = ["請輸入姓名：", "請輸入電話："]

AMY = "Amy: 0912345678"
BOB = "Bob: 0922333444"
UNCHANGED = [AMY, BOB, "共 2 筆"]


def run(name, num):
    """執行 dict_3.py，依序輸入姓名和電話，回傳去掉提示文字後的輸出。"""
    result = subprocess.run(
        [sys.executable, str(PROGRAM)],
        input=f"{name}\n{num}\n",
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


# 每組：(姓名, 電話, 第 1 行訊息, 之後的通訊錄)
CASES = {
    # 範例：Amy 已存在 → 更新，先印舊號碼再改
    "update_amy": ("Amy", "0911222333",
                   "已更新 Amy：0912345678 -> 0911222333",
                   ["Amy: 0911222333", BOB, "共 2 筆"]),
    # 更新 Bob：更新不會改變原本的順序，Amy 還是在前面
    "update_bob": ("Bob", "0955666777",
                   "已更新 Bob：0922333444 -> 0955666777",
                   [AMY, "Bob: 0955666777", "共 2 筆"]),
    # 新的人 → 新增，排在最後面
    "add_cat": ("Cat", "0933444555",
                "已新增 Cat",
                [AMY, BOB, "Cat: 0933444555", "共 3 筆"]),
    # 電話要當「字串」存：轉成 int 的話開頭的 0 會不見
    "keep_leading_zero": ("Dan", "0900000000",
                          "已新增 Dan",
                          [AMY, BOB, "Dan: 0900000000", "共 3 筆"]),
    # 9 位數：太短
    "too_short": ("Amy", "091234567", "電話格式錯誤", UNCHANGED),
    # 11 位數：太長
    "too_long": ("Amy", "09123456789", "電話格式錯誤", UNCHANGED),
    # 10 位數字但不是 09 開頭
    "not_09": ("Amy", "0812345678", "電話格式錯誤", UNCHANGED),
    # 10 個字元但混了英文字母
    "not_digit": ("Amy", "09123abc78", "電話格式錯誤", UNCHANGED),
    # 新的人 + 格式錯：不能新增，通訊錄還是 2 筆
    "bad_new_person": ("Cat", "0912-345-678", "電話格式錯誤", UNCHANGED),
}
params = pytest.mark.parametrize("case", CASES.values(), ids=CASES.keys())


class TestPrompt:
    def test_prompt_text(self):
        result = subprocess.run(
            [sys.executable, str(PROGRAM)], input="Amy\n0911222333\n",
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        assert result.stdout.startswith(PROMPTS[0] + PROMPTS[1]), \
            "兩次 input() 的提示文字要是「請輸入姓名：」和「請輸入電話：」"


class TestMessage:
    """第 1 行：已更新（含舊、新號碼）／已新增／電話格式錯誤。"""

    @params
    def test_message(self, case):
        name, num, message, _ = case
        out = run(name, num)
        assert out, "沒有任何輸出"
        assert out[0] == message


class TestPhoneBook:
    """第 2 行之後：通訊錄每一筆「姓名: 電話」，最後「共 N 筆」。格式錯也要印。"""

    @params
    def test_phone_book(self, case):
        name, num, _, book = case
        assert run(name, num)[1:] == book


class TestWholeOutput:
    """整體輸出完全正確，沒有多印其他東西。"""

    @params
    def test_exact_output(self, case):
        name, num, message, book = case
        assert run(name, num) == [message] + book
