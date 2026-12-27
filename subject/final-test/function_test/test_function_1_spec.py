"""
函式 實作題 1. BMI 計算函式：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/function_test/test_function_1_spec.py -v
    pytest subject/final-test/function_test/test_function_1_spec.py -x   # 第一個失敗就停

怎麼測：
  1. 直接呼叫你的函式，檢查「回傳值」（用 print 印出來不算回傳）：
       bmi(170, 65) → 22.5        level(22.5) → "正常"
  2. 執行整支程式，把身高、體重餵給 input()，再比對 print 出來的每一行。
     提示文字「請輸入身高(公分)：」「請輸入體重(公斤)：」會先被拿掉再比對
     （提示文字的括號是半形，冒號是全形）。
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("function_1.py")
PROMPT_H = "請輸入身高(公分)："
PROMPT_W = "請輸入體重(公斤)："
MARK = "@@回傳值@@"


def execute(height, weight, extra=""):
    """執行 function_1.py（extra 是接在最後面多執行的程式），回傳完整輸出。"""
    source = PROGRAM.read_text(encoding="utf-8") + "\n" + extra
    result = subprocess.run(
        [sys.executable, "-X", "utf8", "-c", source],
        input=f"{height}\n{weight}\n",
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


def run(height, weight):
    """回傳去掉提示文字後的輸出（一行一個元素）。"""
    out = execute(height, weight)
    return out.replace(PROMPT_H, "").replace(PROMPT_W, "").splitlines()


def call(expression):
    """跑完程式後再呼叫一次函式，例如 call("bmi(170, 65)")，拿到它的回傳值。"""
    out = execute(170, 65, f"print({MARK!r} + repr({expression}))")
    value = ast.literal_eval(out.split(MARK)[-1].strip())
    assert value is not None, f"{expression} 回傳 None：函式裡是不是忘了 return？"
    return value


class TestBmi:
    """bmi(h, w)：身高用公分傳進去，回傳四捨五入到小數 1 位的數字。"""

    @pytest.mark.parametrize("h, w, expected", [
        (170, 65, 22.5),
        (160, 45, 17.6),
        (180, 100, 30.9),
        (165.5, 58.2, 21.2),
        (100, 24, 24.0),
    ])
    def test_bmi(self, h, w, expected):
        assert call(f"bmi({h}, {w})") == expected


class TestLevel:
    """level(b)：每個分界點的兩邊都檢查。"""

    @pytest.mark.parametrize("b, expected", [
        (10.0, "過輕"), (18.4, "過輕"),
        (18.5, "正常"), (23.9, "正常"),
        (24.0, "過重"), (26.9, "過重"),
        (27.0, "肥胖"), (40.0, "肥胖"),
    ])
    def test_level(self, b, expected):
        assert call(f"level({b})") == expected


class TestPrompt:
    def test_prompt_text(self):
        assert execute(170, 65).startswith(PROMPT_H + PROMPT_W), \
            "提示文字要依序是「請輸入身高(公分)：」和「請輸入體重(公斤)：」"


class TestProgram:
    """執行整支程式，輸出要完全正確。"""

    @pytest.mark.parametrize("h, w, expected", [
        # 範例
        ("170", "65", ["BMI：22.5", "等級：正常"]),
        ("160", "45", ["BMI：17.6", "等級：過輕"]),
        ("170", "75", ["BMI：26.0", "等級：過重"]),
        ("180", "100", ["BMI：30.9", "等級：肥胖"]),
        # 身高、體重有小數
        ("165.5", "58.2", ["BMI：21.2", "等級：正常"]),
        # 原始值 23.96，四捨五入後是 24.0：要用 24.0 判斷，所以是過重
        ("100", "23.96", ["BMI：24.0", "等級：過重"]),
        # 原始值 18.46，四捨五入後是 18.5：正常
        ("100", "18.46", ["BMI：18.5", "等級：正常"]),
    ], ids=["example", "thin", "over", "fat", "decimal", "round_to_24", "round_to_18_5"])
    def test_exact_output(self, h, w, expected):
        assert run(h, w) == expected
