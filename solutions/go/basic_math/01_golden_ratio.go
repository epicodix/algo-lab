/*
[문제 01] 여유 황금비 (Golden Ratio with Margin)
[키워드 독해]
- "float64(W) / float64(H)" -> Go의 정수 나눗셈 방지 (float64로 형변환 필수)
- "math.Abs()" -> 절댓값 함수 활용
*/
package main

import (
	"fmt"
	"math"
)

func solve() {
	var W, H float64
	_, err := fmt.Scan(&W, &H)
	if err != nil || H == 0 {
		return
	}

	ratio := W / H
	const GOLDEN_RATIO = 1.618
	const MARGIN = 0.01 // 허용 오차 (0.01로 가정)

	// 절댓값 차이가 MARGIN 이하인지 확인
	if math.Abs(ratio-GOLDEN_RATIO) <= MARGIN {
		fmt.Println("YES")
	} else {
		fmt.Println("NO")
	}
}

func main() {
	solve()
}
