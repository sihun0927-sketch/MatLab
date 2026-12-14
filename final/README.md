# 기말 대비 객관식 97문제 (final)

Holly Moore, *MATLAB for Engineers* 6th ed. 강의 슬라이드 Chapter 9~13에서 장마다 20문제씩 만든 객관식 문제집이다. 13장은 시험 범위(13_2 PDF 33쪽까지) 밖 3문제를 빼서 17문제다.

- 전부 **단일 정답** 객관식이고 보기는 5개(일부 6개)다. 난이도는 중.
- 장 안에서는 슬라이드 절 순서대로 배치했다. 문제 제목에 절 번호와 유형이 있다.
- 출제 근거는 슬라이드에 나온 내용뿐이다. 노트의 `[보강]` 내용은 문제에 쓰지 않았다.
- **MATLAB으로 실행해 검증하지 않았다.** 코드는 손으로 추적했고, 작성 후 다른 검토자가 답을 보지 않고 다시 풀어 대조했다. 확신이 덜한 출력은 해답에 `> **[확인 필요]**`로 표시했다.
- 12장은 이 PC에 Symbolic Math Toolbox가 없어 슬라이드 화면의 출력을 표시 형태의 근거로 삼았다.
- 정답은 문제 파일에 없다. `solutions.md`에 정답표, 풀이, 오답 보기별 해설이 있다.

| 장 | 주제 | 문제 | 해답 |
|---|---|---|---|
| 9 | Repetition Structures | [ch09/problems.md](ch09/problems.md) | [ch09/solutions.md](ch09/solutions.md) |
| 10 | Matrix Algebra | [ch10/problems.md](ch10/problems.md) | [ch10/solutions.md](ch10/solutions.md) |
| 11 | Other Kinds of Arrays | [ch11/problems.md](ch11/problems.md) | [ch11/solutions.md](ch11/solutions.md) |
| 12 | Symbolic Mathematics | [ch12/problems.md](ch12/problems.md) | [ch12/solutions.md](ch12/solutions.md) |
| 13 | Numerical Techniques | [ch13/problems.md](ch13/problems.md) | [ch13/solutions.md](ch13/solutions.md) |

## 전체 색인

정답은 싣지 않는다.

| 문제 | 절 | 유형 | 주제 |
|---|---|---|---|
| [09-01](ch09/problems.md) | 도입 | 옳은 설명 고르기 | loop 다섯 부분, loop 종류 선택 |
| [09-02](ch09/problems.md) | 도입 | 같은 결과를 내는 코드 고르기 | loop 대신 logical indexing |
| [09-03](ch09/problems.md) | 9.1 | 출력 고르기 | 벡터 리터럴 index array, index 최종값 |
| [09-04](ch09/problems.md) | 9.1 | 오류가 나는 줄·원인 고르기 | `p = …`는 스칼라 덮어쓰기 |
| [09-05](ch09/problems.md) | 9.1 | 같은 결과를 내는 코드 고르기 | vectorize, `^` vs `.^` |
| [09-06](ch09/problems.md) | 9.1 | 빈칸에 들어갈 코드 고르기 | `1:length(x)` index array |
| [09-07](ch09/problems.md) | 9.1 | 출력 고르기 | running total 초기화 위치 |
| [09-08](ch09/problems.md) | 9.1 | 출력 고르기 | 2차원 index array는 열 단위 |
| [09-09](ch09/problems.md) | 9.1 | 틀린 설명 고르기 | `for` loop 규칙 |
| [09-10](ch09/problems.md) | 9.1 | 출력 고르기 | `start:inc:final`, string 이어 붙이기 |
| [09-11](ch09/problems.md) | 9.2 | 출력 고르기 | index 아닌 기준, 마지막 값이 기준 초과 |
| [09-12](ch09/problems.md) | 9.2 | 같은 결과를 내는 코드 고르기 | while 초기화·증가 순서 |
| [09-13](ch09/problems.md) | 9.2 | 옳은 설명 고르기 | `input` 오류 검사, `<` vs `<=` |
| [09-14](ch09/problems.md) | 9.3 | 출력 고르기 | `break` 후 loop 뒤로 |
| [09-15](ch09/problems.md) | 9.3 | 빈칸에 들어갈 코드 고르기 | `continue` vs `break` |
| [09-16](ch09/problems.md) | 9.4 | 출력 고르기 | `while (1)` + `break` |
| [09-17](ch09/problems.md) | 9.4 | 옳은 설명 고르기 | 0이 아니면 참, midpoint break |
| [09-18](ch09/problems.md) | 9.5 | 출력 고르기 | 중첩 loop로 열별 최솟값 |
| [09-19](ch09/problems.md) | 9.6 | 옳은 설명 고르기 | 경과 시간, `timeit`, 메모리 재할당 |
| [09-20](ch09/problems.md) | 9.6 | 빈칸에 들어갈 코드 고르기 | 사전할당 `B = A` |
| [10-01](ch10/problems.md) | 10.1.1 | 출력 고르기 | transpose 후 행 인덱싱 |
| [10-02](ch10/problems.md) | 10.1.1 | 출력 고르기 | 복소수 transpose는 켤레 |
| [10-03](ch10/problems.md) | 10.1.2 | 같은 결과 고르기 | `dot` = `sum(.*)`, 순서·행열 무관 |
| [10-04](ch10/problems.md) | 10.1.2 | 오류 고르기 | `dot`은 원소 수가 같아야 한다 |
| [10-05](ch10/problems.md) | 10.1.3 | 출력 고르기 | 행렬 곱 원소 = 행·열 dot product |
| [10-06](ch10/problems.md) | 10.1.3 | 옳은 설명 고르기 | (m×n)(n×p) → m×p |
| [10-07](ch10/problems.md) | 10.1.3 | 출력 고르기 | 정사각 행렬도 AB ≠ BA |
| [10-08](ch10/problems.md) | 10.1.4 | 같은 결과 고르기 | `M^2` = `M*M` vs `M.^2` |
| [10-09](ch10/problems.md) | 10.1.5 | 옳은 설명 고르기 | `inv(A)` = `A^-1`, round-off, 자연로그 |
| [10-10](ch10/problems.md) | 10.1.5 | 같은 결과 고르기 | A·A⁻¹ = A⁻¹·A = I |
| [10-11](ch10/problems.md) | 10.1.6 | 오류 고르기 | singular 행렬의 `inv`는 경고 + Inf |
| [10-12](ch10/problems.md) | 10.1.6 | 옳은 설명 고르기 | close to singular / badly scaled |
| [10-13](ch10/problems.md) | 10.1.7 | 출력 고르기 | `cross(B,A) = -cross(A,B)` |
| [10-14](ch10/problems.md) | 10.1.8 | 빈칸 고르기 | `eye(n)` 단위 행렬 |
| [10-15](ch10/problems.md) | 10.2.1 | 빈칸 고르기 | 계수 행렬 구성과 `X = A^-1*B` 순서 |
| [10-16](ch10/problems.md) | 10.2.2 | 옳은 설명 고르기 | over-defined, least squares |
| [10-17](ch10/problems.md) | 10.2.2 | 출력 고르기 | consistent over-defined 시스템의 `\` |
| [10-18](ch10/problems.md) | 10.2.2 | 옳은 설명 고르기 | under-defined는 정확, inconsistent는 잔차 |
| [10-19](ch10/problems.md) | 10.2.3 | 빈칸 고르기 | `rref([A, B])`, 해는 마지막 열 |
| [10-20](ch10/problems.md) | 10.3 | 틀린 설명 고르기 | `pascal`, `magic`, `rosser`, `gallery` |
| [11-01](ch11/problems.md) | 11.1 | 옳은 설명 고르기 | realmax/realmin, Inf·0, single 범위 |
| [11-02](ch11/problems.md) | 11.1 | 옳은 설명 고르기 | double·single·integer 바이트 수 |
| [11-03](ch11/problems.md) | 11.1 | 출력 고르기 | cumsum 부분합 |
| [11-04](ch11/problems.md) | 11.2 | 빈칸에 들어갈 코드 고르기 | char 함수의 padding |
| [11-05](ch11/problems.md) | 11.2 | 출력 고르기 | 'B'+2 vs "B"+2 vs ['B',67] |
| [11-06](ch11/problems.md) | 11.2 | 같은 결과를 내는 코드 고르기 | 문자·숫자 혼합 배열은 char |
| [11-07](ch11/problems.md) | 11.3 | 옳은 설명 고르기 | symbolic array, syms |
| [11-08](ch11/problems.md) | 11.4 | 출력 고르기 | logical indexing |
| [11-09](ch11/problems.md) | 11.4 | 같은 결과를 내는 코드 고르기 | find(z)와 find(x>y) |
| [11-10](ch11/problems.md) | 11.5 | 옳은 설명 고르기 | sparse 저장 방식 |
| [11-11](ch11/problems.md) | 11.6 | 출력 고르기 | categories 정렬, find(G=='low') |
| [11-12](ch11/problems.md) | 11.7 | 출력 고르기 | datetime 차이는 duration, 윤년 |
| [11-13](ch11/problems.md) | 11.7 | 옳은 설명 고르기 | double 날짜 vs ConvertFrom 그래프 |
| [11-14](ch11/problems.md) | 11.8 | 출력 고르기 | cat(3,…)과 squeeze |
| [11-15](ch11/problems.md) | 11.9 | 출력 고르기 | c{k}(i,j) 인덱싱 |
| [11-16](ch11/problems.md) | 11.9 | 오류가 나는 줄·원인 고르기 | ( )는 cell, { }는 내용물 |
| [11-17](ch11/problems.md) | 11.10 | 옳은 설명 고르기 | struct 확장과 빈 field |
| [11-18](ch11/problems.md) | 11.11 | 빈칸에 들어갈 코드 고르기 | 'VariableNames' 작은따옴표 |
| [11-19](ch11/problems.md) | 11.11 | 옳은 설명 고르기 | RowNames 인덱싱, T(r,c)는 table, uiimport |
| [11-20](ch11/problems.md) | 11.12 | 출력 고르기 | synchronize 결과 크기와 NaN |
| [12-01](ch12/problems.md) | 12.1 | 옳은 설명 고르기 | symbolic 결과는 들여쓰지 않음, 단순화의 정보 손실, `==` |
| [12-02](ch12/problems.md) | 12.1 | 같은 결과를 내는 코드 고르기 | x가 symbolic이면 함수를 한 단계로 정의 |
| [12-03](ch12/problems.md) | 12.1.2 | 출력 고르기 | 자동 항 정리와 `simplify` |
| [12-04](ch12/problems.md) | 12.2.1 | 옳은 설명 고르기 | `solve`의 기본 변수(x에 가장 가까운 글자), 2×1 sym |
| [12-05](ch12/problems.md) | 12.2.1 | 빈칸에 들어갈 코드 고르기 | expression = 0 전략, `=` 금지 |
| [12-06](ch12/problems.md) | 12.2.2 | 출력 고르기 | `[P,Q,R] = solve(...)`는 알파벳 순 |
| [12-07](ch12/problems.md) | 12.2.2 | 빈칸에 들어갈 코드 고르기 | 연립 `solve` 결과 structure, dot 문법 |
| [12-08](ch12/problems.md) | 12.2.3 | 출력 고르기 | `subs` 여러 변수·배열 대입, 원본 불변 |
| [12-09](ch12/problems.md) | 12.2.3 | 같은 결과를 내는 코드 고르기 | `symfun` 호출과 `subs` |
| [12-10](ch12/problems.md) | 12.3 | 옳은 설명 고르기 | `fplot` 기본 범위 −5~5, `figure`, 대응표 |
| [12-11](ch12/problems.md) | 12.4 | 출력 고르기 | 단위 비 `simplify` → `double` |
| [12-12](ch12/problems.md) | 12.4 | 오류가 나는 줄·원인 고르기 | `u.feet` 미정의, `u.ft` |
| [12-13](ch12/problems.md) | 12.4 | 출력 고르기 | 온도 차 vs `"Temperature","Absolute"`, `separateUnits` |
| [12-14](ch12/problems.md) | 12.5.1 | 출력 고르기 | `diff` 기본 변수 x, 차수, 변수+차수 |
| [12-15](ch12/problems.md) | 12.5.1 | 같은 결과를 내는 코드 고르기 | 가속도 = `diff(h,2)` |
| [12-16](ch12/problems.md) | 12.5.2 | 출력 고르기 | `int` 기본 변수 x, 다른 변수는 상수 |
| [12-17](ch12/problems.md) | 12.5.2 | 출력 고르기 | 정적분 `int(y,a,b)`, `int(y,z,a,b)` |
| [12-18](ch12/problems.md) | 12.6.1 | 빈칸에 들어갈 코드 고르기 | `dsolve` 경계 조건(이름 붙인 조건) |
| [12-19](ch12/problems.md) | 12.6.2 | 틀린 설명 고르기 | 2차 ODE, `Dx = diff(x)`, 초기값·경계값, 못 푸는 ODE |
| [12-20](ch12/problems.md) | 12.7 | 옳은 설명 고르기 | `matlabFunction`, symfun 결과 sym vs handle 결과 double |
| [13-01](ch13/problems.md) | 13.1.1 | 출력 고르기 | `interp1` 기본 linear, 셋째 입력에 벡터 |
| [13-02](ch13/problems.md) | 13.1.2 | 옳은 설명 고르기 | `"spline"`은 넷째 입력, 3차 다항식·최소 4점, 끝 글자 숫자 1 |
| [13-03](ch13/problems.md) | 13.1.3 | 출력 고르기 | `'linear','extrap'` 외삽은 마지막 선분 연장 |
| [13-04](ch13/problems.md) | 13.1.4 | 출력 고르기 | `interp1` 두 번으로 이중 선형 보간 |
| [13-05](ch13/problems.md) | 13.2.1 | 출력 고르기 | residual 제곱합, 최소인 모델이 best fit |
| [13-06](ch13/problems.md) | 13.2.2 | 빈칸에 들어갈 코드 고르기 | 원점 통과 회귀는 열벡터 좌나눗셈 `x'\y'` |
| [13-07](ch13/problems.md) | 13.2.3 | 출력 고르기 | `polyfit(x,y,2)` 계수는 높은 차수부터 3개 |
| [13-08](ch13/problems.md) | 13.2.4 | 같은 결과를 내는 코드 고르기 | `polyval(a,x)`와 계수 순서, `.^` |
| [13-09](ch13/problems.md) | 13.3 | 옳은 설명 고르기 | figure의 Tools → Basic Fitting, Curve Fitting Toolbox |
| [13-10](ch13/problems.md) | 13.4 | 출력 고르기 | `diff`는 원소 하나 적고 구간 사이의 기울기 |
| [13-11](ch13/problems.md) | 13.4.2 | 출력 고르기 | `gradient`: 첫 점 forward, 끝 점 backward, 나머지 central |
| [13-12](ch13/problems.md) | 13.4.2 | 빈칸에 들어갈 코드 고르기 | backward는 같은 값을 마지막 점에 배정 `[NaN, d]` |
| [13-13](ch13/problems.md) | 13.5 | 출력 고르기 | `trapz(x,y)` 사다리꼴 넓이 합 |
| [13-14](ch13/problems.md) | 13.5 | 빈칸에 들어갈 코드 고르기 | `integral(handle, 하한, 상한)` |
| [13-15](ch13/problems.md) | 13.6 | 오류가 나는 줄·원인 고르기 | ODE 함수는 `(t,y)` 두 입력, 식에 y가 없어도 |
| [13-16](ch13/problems.md) | 13.6 | 틀린 설명 고르기 | 초기 조건 = tspan 시작 시각, 출력 없으면 그래프, solver 표 |
| [13-17](ch13/problems.md) | 13.6.1 | 오류가 나는 줄·원인 고르기 | 연립 ODE 함수의 출력은 열벡터 |

## 고난도 30문제 (hard)

Chapter 8~13에서 장마다 5문제씩 만든 **난이도 어려움** 객관식이다. 형식은 위와 같고(단일 정답, 보기 5개, MATLAB 실행 검증 없음, 답을 가린 재풀이로 대조), 한 문제에 개념 두세 개를 엮었다. 문제: [hard/problems.md](hard/problems.md) · 해답: [hard/solutions.md](hard/solutions.md)

| 문제 | 절 | 유형 | 주제 |
|---|---|---|---|
| [H08-01](hard/problems.md) | 8.1 | 실행 후 변수 값 | 관계 연산자 + `&`, `\|`, `~`, `xor`, logical 배열의 `sum` |
| [H08-02](hard/problems.md) | 8.3 | 출력 고르기 | 2차원 `find`의 열 우선 번호, `[r, c] = find`, `find`는 값이 아니라 인덱스 |
| [H08-03](hard/problems.md) | 8.4 | 실행 후 변수 값 | logical indexing으로 값 바꾸기, 바뀐 뒤의 `find`, `~mask & 조건` |
| [H08-04](hard/problems.md) | 8.5.1~8.5.2 | 출력 고르기 | 배열 조건의 `if`는 모든 원소가 참일 때만 참, `if/else`, `find` 결과로 비교 |
| [H08-05](hard/problems.md) | 8.5.3~8.5.5 | 빈칸에 들어갈 코드 | `menu`는 버튼 번호를 돌려준다, `elseif` 조건 순서와 경계값 |
| [H09-01](hard/problems.md) | 9.1 | 실행 후 변수 값 고르기 | 2차원 index array는 열 단위 + `d(n)` 배열 누적 |
| [H09-02](hard/problems.md) | 9.2 | 출력 고르기 | index가 아닌 `while` 기준 + `if`/`else` + 카운터로 배열 늘리기 |
| [H09-03](hard/problems.md) | 9.3 | 출력 고르기 | 중첩 loop 안의 `break`(안쪽만 종료)와 `continue`(이번 pass만 건너뜀) |
| [H09-04](hard/problems.md) | 9.4 | 빈칸에 들어갈 코드 고르기 | midpoint break loop의 탈출 조건과 위치, "0이 아니면 참" |
| [H09-05](hard/problems.md) | 9.6 | 옳은 설명 고르기 | `length` vs 원소 수 + linear index, 사전할당, 경과 시간 측정 |
| [H10-01](hard/problems.md) | 10.1.3 | 빈칸 고르기 | outer product `u'*v`, 행렬 곱 차원, 열 인덱싱 |
| [H10-02](hard/problems.md) | 10.1.5 | 옳은 설명 고르기 | `A^-1` vs `A.^-1`, `A^2` vs `A.*A`, 역행렬과의 곱 |
| [H10-03](hard/problems.md) | 10.1.7 | 출력 고르기 | `eye` 행·열로 단위 벡터 만들기, `cross` 순서·성분 공식, 직교성 |
| [H10-04](hard/problems.md) | 10.2.2 | 옳은 설명 고르기 | over-defined 시스템의 `\` — consistent면 같은 해, inconsistent면 least squares |
| [H10-05](hard/problems.md) | 10.2.3 | 출력 고르기 | `magic(3)` 열 인덱싱 + `pascal(3)` 계수 행렬 + `rref([A, B])` 해는 마지막 열 |
| [H11-01](hard/problems.md) | 11.1 | Workspace 값 계산 | `double·single·int16·복소수·uint8 바이트 수` |
| [H11-02](hard/problems.md) | 11.2 | 실행 후 변수 값 | `char 산술, 문자·숫자 혼합 배열, string +, char padding` |
| [H11-03](hard/problems.md) | 11.6 | 출력 고르기 | `categories 정렬 + find + logical indexing` |
| [H11-04](hard/problems.md) | 11.8 | 출력 고르기 | `cat(3,…)·squeeze·cat(1,…)` |
| [H11-05](hard/problems.md) | 11.10 | 옳은 설명 고르기 | `struct 확장·빈 field·field 안의 cell 인덱싱` |
| [H12-01](hard/problems.md) | 12.1.2·12.2.1 | 실행 후 변수 값 | `simplify` 결과 미저장, `solve(== 7)`의 근 2개, `subs` |
| [H12-02](hard/problems.md) | 12.2.2 | 출력 고르기 | `[A,B,C] = solve(...)`는 알파벳 순, structure는 field 이름 |
| [H12-03](hard/problems.md) | 12.2.3 | 출력 고르기 | `symfun` 인수 순서 `[y, x]`, `subs` 배열 대입, 원본 불변 |
| [H12-04](hard/problems.md) | 12.5.1·12.5.2 | 같은 결과를 내는 코드 고르기 | `diff`·`int`의 기본 변수 x, 변수가 하나뿐일 때의 기본 변수, 정적분 |
| [H12-05](hard/problems.md) | 12.6.1·12.7 | 틀린 설명 고르기 | `dsolve` 경계 조건, `matlabFunction` 결과는 double |
| [H13-01](hard/problems.md) | 13.1.1~13.1.3 | 실행 후 변수 값 | `interp1` linear 보간 + `'linear','extrap'` 외삽 + logical indexing |
| [H13-02](hard/problems.md) | 13.1.4 | 같은 결과를 내는 코드 | 이중 선형 보간 `interp1` 두 번 = `interp2(x,y,z,xq,yq)` 입력 순서 |
| [H13-03](hard/problems.md) | 13.2.1~13.2.4 | 출력 고르기 | `polyfit` 1차(계수 순서) vs 원점 통과 `x'\y'`, 잔차 제곱합 `sum(r.^2)` |
| [H13-04](hard/problems.md) | 13.4~13.5 | 옳은 설명 고르기 | `diff`(forward/backward 배정), `gradient(y,x)` vs `gradient(y)`, `trapz(x,y)` vs `trapz(y)` |
| [H13-05](hard/problems.md) | 13.6~13.6.1 | 올바른 코드 고르기 | 연립 ODE solver 호출 — handle(`@`), 열벡터 출력, 입력 순서, 초기 조건 개수 |

## 초고난도 30문제 (ultra)

Chapter 8~13에서 장마다 5문제씩 만든 **초고난도** 객관식이다. 형식은 위와 같고(단일 정답, 보기 5개, MATLAB 실행 검증 없음, 답을 가린 재풀이로 대조), 한 문제에 개념 서너 개를 앞 장 내용과 함께 엮었다. 문제: [ultra/problems.md](ultra/problems.md) · 해답: [ultra/solutions.md](ultra/solutions.md)

| 문제 | 절 | 유형 | 주제 |
|---|---|---|---|
| [U08-01](ultra/problems.md) | 8.3 | 출력 고르기 | 2차원 `find`의 열 우선 번호와 `[r, c]` 출력, `A(r, c)`는 짝이 아니라 부분행렬, `fprintf`의 열 순서 소비 |
| [U08-02](ultra/problems.md) | 8.4 | 같은 결과를 내는 코드 | mask를 한 번 만들어 고정하면 순서와 무관, 바뀐 배열로 mask를 다시 만들면 결과가 달라짐, 고르기는 원소를 압축함, 0 경계 |
| [U08-03](ultra/problems.md) | 8.5.1~8.5.4 | 실행 후 변수 값 | 배열 조건의 `if`/`elseif`는 모든 원소가 참일 때만 참, `switch`와 `mod`, `find`는 인덱스를 돌려줌 |
| [U08-04](ultra/problems.md) | 8.5.4~8.5.5 | 옳은 설명 고르기 | `menu`는 버튼 번호를 돌려줌, 숫자 `switch`와 string `switch`, 맞는 `case`가 없으면 그냥 지나감, `find`는 인덱스, 배열 조건의 `if`, 처음 참인 블록 하나만 실행 |
| [U08-05](ultra/problems.md) | 8.1·8.2 | 빈칸에 들어갈 코드 | pseudocode를 코드로 채우기, "정확히 하나"는 `xor` 또는 or-and-not, 경계 `>=`, `fprintf`의 열 순서 소비와 행 쌓기 `[id; d]` |
| [U09-01](ultra/problems.md) | 9.1 | 출력 고르기 | `for` index array가 전치 행렬일 때 열 단위 반복 + logical indexing + linear index + `fprintf` 벡터 재사용 |
| [U09-02](ultra/problems.md) | 9.3 | 옳은 설명 고르기 | `while` 안의 `continue`와 `break`, `continue`가 갱신을 건너뛸 때의 무한 루프, 변형별 추적 |
| [U09-03](ultra/problems.md) | 9.5 | 빈칸에 들어갈 코드 고르기 | 중첩 loop에서 안쪽 loop만 끝내는 `break`, 안쪽 index 범위에 따른 비교 횟수, loop 뒤 index의 마지막 값 |
| [U09-04](ultra/problems.md) | 9.2 | 실행 후 변수 값 고르기 | 배열 기준 `while`(모든 원소가 참일 때만 반복) + 기준은 pass 맨 앞에서만 검사 + logical indexing 대입 + `rem` 순환 인덱스 + 배열 확장의 0 채우기 |
| [U09-05](ultra/problems.md) | 9.4 | 같은 결과를 내는 코드 고르기 | midpoint break loop를 `while` 기준·`for` loop로 바꿔 쓰기, 0이 아니면 참(-1도 참), 경계값 `>` 대 `<`, 검사 위치, `for` index가 마지막 값을 유지 |
| [U10-01](ultra/problems.md) | 10.1.4 | 출력 고르기 | `for` 누적 행렬 곱 `A^3` vs `A.^3`, transpose 행렬의 `find` 선형 인덱스를 원래 행렬에 쓰기 |
| [U10-02](ultra/problems.md) | 10.1.6·10.1.8 | 빈칸에 들어갈 코드 | `det` 손계산, `A + k`와 `A + k*eye(2)`의 차이, `.*eye`는 대각 마스크, `eye(2)^k`는 단위 행렬 |
| [U10-03](ultra/problems.md) | 10.2.1 | 옳은 설명 고르기 | `inv(A)*B`와 `B*inv(A)`의 차이, 우변을 열로 읽기, `(MN)' = N'M'`와 `inv(A')` |
| [U10-04](ultra/problems.md) | 10.1.2 | 출력 고르기 | outer product `u'*v`의 구조, column-major linear index `3:3:end`, 행×열 `*`와 행·열을 섞은 `dot` |
| [U10-05](ultra/problems.md) | 10.2.2 | 빈칸에 들어갈 코드 | `A\x` = A⁻¹x 반복과 `A'\x`, `A*x`, `A'*x`의 차이, 2×2 역행렬 손계산, `while` 종료 시점과 반복 횟수 |
| [U11-01](ultra/problems.md) | 11.9 | 출력 고르기 | cell의 `( )`와 `{ }` 대입, 열 우선 linear index, char 산술, loop 누적 |
| [U11-02](ultra/problems.md) | 11.11 | 오류가 나는 줄·원인 | table 열 이름 변경, dot 문법과 logical indexing 대입, string과 숫자의 `+`, 행 이름 중복 |
| [U11-03](ultra/problems.md) | 11.12 | 옳은 설명 고르기 | synchronize의 union·linear 보간, 같은 열 이름의 접미사, 기본 synchronize의 NaN, logical indexing |
| [U11-04](ultra/problems.md) | 11.4 | 출력 고르기 | logical끼리 더하면 double(값 2 가능), logical 변환과 logical indexing, double 인덱스의 반복 허용, `~L`에 0이 포함되는 대입 |
| [U11-05](ultra/problems.md) | 11.7 | 옳은 설명 고르기 | yyyymmdd 숫자의 뺄셈과 datetime의 diff 비교, 월 경계와 윤년, find의 인덱스 반환, 인덱스 이동 |
| [U12-01](ultra/problems.md) | 12.1·12.2.3 | 실행 후 변수 값 | symbolic function 인수의 위치 대응, 입력 변수 이름 덮어쓰기, subs 배열 대입 |
| [U12-02](ultra/problems.md) | 12.4 | 출력 고르기 | unitConvert 온도 차와 Absolute, separateUnits, 역순 인덱싱과 fprintf 벡터 소비 |
| [U12-03](ultra/problems.md) | 12.6.2 | 옳은 설명 고르기 | 2차 dsolve의 초기값 문제와 경계값 문제, 같은 해가 나오는 경우, subs 배열과 논리 인덱싱 |
| [U12-04](ultra/problems.md) | 12.2.2·12.5.2 | 실행 후 변수 값 | 연립방정식 다중 출력의 알파벳 순서, 정적분의 기본 변수 x와 아래끝, subs 배열 대입과 logical indexing |
| [U12-05](ultra/problems.md) | 12.5.1·12.7 | 옳은 설명 고르기 | 2차 도함수 diff(y,2), matlabFunction의 array 연산자와 double 결과, anonymous function의 값 박제, & 조합 mask |
| [U13-01](ultra/problems.md) | 13.1.3~13.1.4 | 실행 후 변수 값 | 행렬 z의 열별 `interp1` 보간 + `'linear','extrap'` 외삽 + `max`의 linear index(열 우선) + logical indexing |
| [U13-02](ultra/problems.md) | 13.4~13.5 | 같은 결과를 내는 코드 | `gradient(v,t)` 양 끝 = forward·backward difference, `trapz(t,v)` = 사다리꼴 합, 입력 순서와 간격 1 가정 |
| [U13-03](ultra/problems.md) | 13.6~13.6.1 | 옳은 설명 고르기 | anonymous function의 값 박제 + 이름 있는 함수의 handle 변수 + 연립 ODE 함수의 열벡터 출력 + 초기 조건은 tspan(1)에서의 값 |
| [U13-04](ultra/problems.md) | 13.2.3~13.2.4 | 실행 후 변수 값 | 점 3개에 2차 `polyfit` = 모든 점을 지나는 다항식 + 계수는 높은 차수부터 + `polyval` + `interp1` linear 외삽은 끝 선분 연장 + `find`는 인덱스 |
| [U13-05](ultra/problems.md) | 13.4.1~13.4.2 | 옳은 설명 고르기 | 간격이 고르지 않은 데이터의 `diff` 기울기 + forward·backward 배정과 NaN 채우기 + 배열 자동 확장 + 두 차분의 평균은 central difference가 아니다 + NaN 전파 |
