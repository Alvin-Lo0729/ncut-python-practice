"""
模組 實作題 5. 自訂模組 mytools：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/module_test/test_module_5_spec.py -v
    pytest subject/final-test/module_test/test_module_5_spec.py -x   # 第一個失敗就停

這題有兩個檔案，放在同一個資料夾：
    mytools.py   自訂模組，寫 bmi(h, w) 和 is_prime(n)
    module_5.py  主程式，用 import mytools 呼叫

怎麼測：
  1. TestMytools：import mytools 之後直接呼叫函式，檢查「回傳值」。
  2. TestRunOrImport：
       直接執行 mytools.py → 印「測試 22.5 True」
       被 import           → 什麼都不印
  3. TestMain：執行 module_5.py，把身高、體重、整數餵給 input()，
     再比對 print 出來的每一行。提示文字「身高(cm)：」「體重(kg)：」「輸入整數：」
     會先被拿掉再比對（括號是半形，冒號是全形）。
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

FOLDER = Path(__file__).parent
MODULE = FOLDER / "mytools.py"
MAIN = FOLDER / "module_5.py"
PROMPTS = ["身高(cm)：", "體重(kg)：", "輸入整數："]


def python(*args, text=""):
    """在這個資料夾執行 python，回傳印出來的內容。"""
    result = subprocess.run(
        [sys.executable, "-X", "utf8", *map(str, args)],
        input=text,
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=FOLDER,
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout


def call(expression):
    """import mytools 之後呼叫函式，例如 call("bmi(170, 65)")，拿到它的回傳值。"""
    out = python("-c", f"import mytools; print('@@' + repr(mytools.{expression}))")
    value = ast.literal_eval(out.split("@@")[-1].strip())
    assert value is not None, f"{expression} 回傳 None：函式裡是不是忘了 return？"
    return value


def run_main(h, w, n):
    """執行 module_5.py，回傳去掉提示文字後的輸出（一行一個元素）。"""
    out = python(MAIN, text=f"{h}\n{w}\n{n}\n")
    for prompt in PROMPTS:
        out = out.replace(prompt, "")
    return out.splitlines()


class TestMytools:
    """mytools.py 裡的兩個函式。"""

    @pytest.mark.parametrize("args, expected", [
        ("170, 65", 22.5), ("160, 45", 17.6), ("180, 100", 30.9), ("165.5, 58.2", 21.2),
    ])
    def test_bmi(self, args, expected):
        assert call(f"bmi({args})") == expected

    @pytest.mark.parametrize("n, expected", [
        (2, True), (3, True), (7, True), (97, True),
        (0, False), (1, False), (-5, False), (4, False), (9, False), (91, False),
    ])
    def test_is_prime(self, n, expected):
        assert call(f"is_prime({n})") is expected


class TestRunOrImport:
    """if __name__ == "__main__": 的作用。"""

    def test_run_directly(self):
        assert python(MODULE).splitlines() == ["測試 22.5 True"]

    def test_import_prints_nothing(self):
        # 先確認函式已經寫好，不然空白檔也會「什麼都不印」
        out = python("-c", "import mytools; mytools.bmi, mytools.is_prime")
        assert out == "", (
            f"被 import 時不該印東西，但印了：{out!r}\n"
            '測試用的 print 要放在 if __name__ == "__main__": 裡面'
        )


class TestMain:
    """主程式 module_5.py。"""

    def test_uses_mytools(self):
        tree = ast.parse(MAIN.read_text(encoding="utf-8"))
        imported, defined = set(), set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                imported.add(node.module)
            elif isinstance(node, ast.FunctionDef):
                defined.add(node.name)
        assert "mytools" in imported, "主程式要 import mytools"
        assert not defined & {"bmi", "is_prime"}, "函式寫在 mytools.py 就好，主程式不用重寫"

    def test_prompt_text(self):
        out = python(MAIN, text="170\n65\n97\n")
        positions = [out.find(prompt) for prompt in PROMPTS]
        assert -1 not in positions and positions == sorted(positions), \
            "提示文字要依序是「身高(cm)：」「體重(kg)：」「輸入整數：」"

    @pytest.mark.parametrize("h, w, n, expected", [
        ("170", "65", "97", ["BMI：22.5", "97 是質數"]),          # 範例
        ("160", "45", "9", ["BMI：17.6", "9 不是質數"]),
        ("165.5", "58.2", "2", ["BMI：21.2", "2 是質數"]),        # 身高、體重有小數
        ("180", "100", "1", ["BMI：30.9", "1 不是質數"]),         # 1 不是質數
    ], ids=["example", "not_prime", "decimal", "one"])
    def test_exact_output(self, h, w, n, expected):
        assert run_main(h, w, n) == expected
