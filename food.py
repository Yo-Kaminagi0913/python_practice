# food.py
import sys
import signal

# 下流が先に終了したときの BrokenPipe 表示を抑える（任意）
signal.signal(signal.SIGPIPE, signal.SIG_DFL)

# プロンプトは stderr（端末）へ
sys.stderr.write('What is your favorite food?\n')
sys.stderr.flush()

# 端末から1行読み取り（パイプではない）
food = sys.stdin.readline()
if not food:
    sys.exit(0)

# 入力だけを stdout（パイプ）へ
sys.stdout.write(food)
sys.stdout.flush()
