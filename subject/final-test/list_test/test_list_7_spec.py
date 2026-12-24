"""
串列 額外練習 2. 矩陣列、行、對角線總和：規格（pytest 版）

執行方式（在專案根目錄）：
    pytest subject/final-test/list_test/test_list_7_spec.py -v
    pytest subject/final-test/list_test/test_list_7_spec.py -x   # 第一個失敗就停

怎麼測：
  測試會真的執行 list_7.py，比對 print 出來的每一行。

  TestOtherMatrix 會偷偷把你程式裡 `a = [...]` 那一行換成別的矩陣（4x4、2x2）
  再執行一次，檢查你的程式是不是「寫死 3」。
  所以請保留 `a = ...` 這個變數名稱，迴圈範圍用 len(a)、len(a[0]) 去問矩陣本身。
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

PROGRAM = Path(__file__).with_name("list_7.py")


def run(matrix=None):
    """執行 list_7.py 並回傳輸出（一行一個元素）。給 matrix 時，先把 a = [...] 換掉。"""
    source = PROGRAM.read_text(encoding="utf-8")
    if matrix is not None:
        tree = ast.parse(source)
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "a" for t in node.targets
            ):
                node.value = ast.parse(repr(matrix), mode="eval").body
                break
        else:
            pytest.fail("程式裡找不到 a = [...] 這一行，請保留變數名稱 a")
        source = ast.unparse(tree)
    result = subprocess.run(
        [sys.executable, "-c", source],
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=5,
    )
    assert result.returncode == 0, f"程式執行出錯：\n{result.stderr}"
    return result.stdout.splitlines()


class TestRowSums:
    """每一列的總和：第 i 列就是 a[i]。"""

    @pytest.mark.parametrize("line", ["第1列總和：6", "第2列總和：15", "第3列總和：24"],
                             ids=["row1", "row2", "row3"])
    def test_row_sum(self, line):
        assert line in run()


class TestColumnSums:
    """每一行的總和：固定 j，讓 i 跑。"""

    @pytest.mark.parametrize("line", ["第1行總和：12", "第2行總和：15", "第3行總和：18"],
                             ids=["col1", "col2", "col3"])
    def test_column_sum(self, line):
        assert line in run()


class TestDiagonal:
    """左上到右下的對角線：a[0][0]、a[1][1]、a[2][2]。"""

    def test_diagonal_sum(self):
        assert "對角線總和：15" in run()


class TestWholeOutput:
    """7 行都要對，順序是：列 → 行 → 對角線，沒有多印其他東西。"""

    def test_exact_output(self):
        assert run() == [
            "第1列總和：6",
            "第2列總和：15",
            "第3列總和：24",
            "第1行總和：12",
            "第2行總和：15",
            "第3行總和：18",
            "對角線總和：15",
        ]


class TestOtherMatrix:
    """換一個矩陣也要算對：迴圈範圍不能寫死 range(3)。"""

    def test_4x4(self):
        assert run([[1, 2, 3, 4],
                    [5, 6, 7, 8],
                    [9, 10, 11, 12],
                    [13, 14, 15, 16]]) == [
            "第1列總和：10",
            "第2列總和：26",
            "第3列總和：42",
            "第4列總和：58",
            "第1行總和：28",
            "第2行總和：32",
            "第3行總和：36",
            "第4行總和：40",
            "對角線總和：34",
        ]

    def test_2x2(self):
        assert run([[5, 1],
                    [2, 7]]) == [
            "第1列總和：6",
            "第2列總和：9",
            "第1行總和：7",
            "第2行總和：8",
            "對角線總和：12",
        ]
