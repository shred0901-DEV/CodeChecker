"""CodeChecker 起動スクリプト
"""
import sys
import os

# pythonw.exe (コンソールなし起動) 時の標準出力/標準エラー None 対策
if sys.stdout is None:
    sys.stdout = open(os.devnull, "w", encoding="utf-8")
if sys.stderr is None:
    sys.stderr = open(os.devnull, "w", encoding="utf-8")

# プロジェクトルートを Python パスに追加
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from codechecker.app import run_app

if __name__ == "__main__":
    run_app()

