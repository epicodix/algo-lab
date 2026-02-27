/*
[문제 03] 운동 중독 플레이어 (Exercise Addict Player)
[키워드 독해]
- "float64(W) * (1 + float64(R)/30.0)" -> 타입 캐스팅이 핵심!
- "math.Floor()" -> 소수점 버림 함수 활용.
*/
package main

import (
	"fmt"
	"math"
)

func solve() {
	var W, R int
	// fmt.Scan(&W, &R)를 사용해 사용자 입력을 받음
	// Go에서는 자료형이 다르면 연산이 안 되므로, 연산 시에 float64로 변환해야 함.
	_, err := fmt.Scan(&W, &R)
	if err != nil {
		return
	}

	// 1RM 공식 적용
	// float64(W)와 float64(R)로 변환 후 연산
	// 30도 30.0으로 표현해 정수 나눗셈 방지
	oneRM := float64(W) * (1 + float64(R)/30.0)
	
	// 소수점 버림 처리
	// 결과를 정수로 출력하기 위해 int64로 변환
	fmt.Printf("%d\n", int64(math.Floor(oneRM)))
}

func main() {
	solve()
}
