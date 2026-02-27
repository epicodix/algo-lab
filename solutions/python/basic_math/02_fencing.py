"""
[문제 02] 울타리 치기 (Perimeter Calculation)
[키워드 독해]
- "울타리를 친다" -> 직사각형 둘레 구하기 (가로 + 세로) * 2
- "가로 N, 세로 M" -> 총 길이는 (N-1) * (M-1)이 아닌 단순 가로/세로 길이 합
"""
import sys

def solve():
    try:
        # 가로(W), 세로(H) 길이 입력
        line = sys.stdin.readline().split()
        if not line: return
        W, H = map(int, line)
        
        # 총 울타리 길이 계산 (둘레)
        perimeter = (W + H) * 2
        print(perimeter)
        
    except ValueError:
        pass

if __name__ == "__main__":
    solve()
""",file_path: