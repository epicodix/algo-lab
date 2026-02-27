/*
[문제 02] 울타리 치기 (Perimeter Calculation)
[키워드 독해]
- "var W, H int" -> 정수형 변수 선언
- "2 * (W + H)" -> 둘레 계산 로직
*/
package main

import "fmt"

func solve() {
	var W, H int
	// 가로와 세로 입력
	_, err := fmt.Scan(&W, &H)
	if err != nil {
		return
	}

	// 직사각형 둘레 구하기
	// (가로 + 세로) * 2
	perimeter := (W + H) * 2
	
	fmt.Printf("%d\n", perimeter)
}

func main() {
	solve()
}
