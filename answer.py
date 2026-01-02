import sys
food = sys.stdin.buffer.readline().strip()
# print('Thanks for letting me know your favorite food is ' + food.decode())
if food:
    # 応答を生成して出力
    print('Thanks for letting me know your favorite food is ' + food.decode())
else:
    print("No input received.")