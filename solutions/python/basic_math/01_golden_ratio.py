"""
[문제 01] 여유 황금비 (Golden Ratio with Margin)
[키워드 독해]
- "비율을 구한다" -> 가로 / 세로 (나눗셈)
- "허용 범위(Margin) 내" -> |(비율) - 1.618| <= 0.01 (또는 주어진 오차)
"""
import sys

def solve():
    try:
        # 가로(W), 세로(H) 입력
        line = sys.stdin.readline().split()
        if not line: return
        W, H = map(float, line)
        
        # 분모가 0인 경우 예외 처리
        if H == 0:
            print("NO")
            return
            
        # 실제 비율 계산
        ratio = W / H
        GOLDEN_RATIO = 1.618
        MARGIN = 0.01 # 문제에서 정의된 허용 오차 (예: 0.01)
        
        # 비율 차이가 허용 범위 내인지 확인
        if abs(ratio - GOLDEN_RATIO) <= MARGIN:
            print("YES")
        else:
            print("NO")
            
    except ValueError:
        pass

if __name__ == "__main__":
    solve()
""",file_path: