"""
[문제 03] 운동 중독 플레이어 (Exercise Addict Player)
[키워드 독해]
- "1RM = W * (1 + R / 30)" -> 공식을 그대로 코드로 옮기기.
- "소수점 이하 버림" -> int() 형변환으로 간단히 해결.
"""
import sys

def solve():
    # 입력을 한 줄로 받아 W와 R을 추출
    # input()보다 sys.stdin.readline()이 대량의 입력 시 유리 (복습 포인트)
    try:
        line = sys.stdin.readline().split()
        if not line: return
        
        W, R = map(int, line)
        
        # 1RM 계산: R/30이 Python3에서는 자동으로 실수(float)가 됨.
        # 따라서 W * (1 + R / 30)는 전체가 실수가 됨.
        one_rm = W * (1 + R / 30)
        
        # 소수점 버림 (정수형 변환)
        print(int(one_rm))
        
    except ValueError:
        pass

if __name__ == "__main__":
    solve()
""",file_path: