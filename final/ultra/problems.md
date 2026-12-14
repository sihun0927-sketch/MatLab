# 기말 대비 초고난도 객관식 30문제 (Chapter 8~13)

범위: Chapter 8~13 슬라이드(13장은 13.6.2까지). 장마다 5문제, 모든 문제는 정답이 하나인 객관식이고 보기는 5개다. 난이도는 초고난도: 한 문제에 개념 서너 개(앞 장 내용 포함)를 엮었고 함정이 두 겹인 문제가 있다. 오답 보기는 특정한 실수를 했을 때 실제로 나오는 값이다.
코드는 MATLAB을 실행하지 않고 손으로 추적해 만들었다. 해답: [solutions.md](solutions.md)

# Chapter 8 — Logical Functions and Selection Structures

## 문제 U08-01 (절 8.3 · 출력 고르기)

다음 코드의 출력을 고르시오. (줄 끝의 공백은 무시한다.)

```matlab
A = [4 9 2;
     7 1 8;
     6 3 5];
k = find(A > 5);
[r, c] = find(A > 5);
fprintf("%d%d ", [r, c]');
fprintf("\n");
fprintf("%d %d %d\n", A(k(3)), numel(A(r, c)), sum(sum(A(r, c))));
```

① 
```
23 12 11 23
9 16 85
```

② 
```
21 31 12 23
9 16 85
```

③ 
```
21 31 12 23
9 4 30
```

④ 
```
12 21 23 31
8 16 85
```

⑤ 
```
21 31 12 23
5 16 85
```

---

## 문제 U08-02 (절 8.4 · 같은 결과를 내는 코드)

다음 코드를 실행한 뒤의 `v`를 기준으로 한다.

```matlab
v = [6 -4 9 0 -7 3 8];
m = v > 0;
v(m) = v(m) - 5;
v(~m) = -v(~m);
```

아래 보기는 모두 `v = [6 -4 9 0 -7 3 8];` 바로 다음 줄부터 실행한다. 실행 후 위 코드와 **같은 `v`** 를 만드는 것을 고르시오.

① 
```matlab
v(v > 0) = v(v > 0) - 5;
v(v <= 0) = -v(v <= 0);
```

② 
```matlab
m = v > 0;
v = [v(m) - 5, -v(~m)];
```

③ 
```matlab
v = (v >= 0) .* (v - 5) - (v < 0) .* v;
```

④ 
```matlab
k = find(v <= 0);
v(k) = -v(k);
v(v > 0) = v(v > 0) - 5;
```

⑤ 
```matlab
m = v > 0;
v(~m) = -v(~m);
v(m) = v(m) - 5;
```

---

## 문제 U08-03 (절 8.5.1~8.5.4 · 실행 후 변수 값)

다음 코드를 실행한 뒤 `t`의 값을 고르시오.

```matlab
x = [3 5 -2 4 1];
n = sum(x > 3);
if x > -2
    t = 1;
elseif x(x ~= -2) >= 1
    t = 2;
else
    t = 3;
end
switch mod(n + t, 3)
    case 1
        t = t + 10;
    case 2
        t = t + 20;
    otherwise
        t = t + 30;
end
k = find(x == max(x));
if x(k:end) > 0
    t = t - k;
elseif k >= t / 11
    t = t + 100 * k;
else
    t = t * 2;
end
```

① `29`

② `222`

③ `212`

④ `46`

⑤ `7`

---

## 문제 U08-04 (절 8.5.4~8.5.5 · 옳은 설명 고르기)

다음 코드를 실행한다. 사용자는 메뉴 창을 닫지 않고 버튼 하나를 반드시 누른다.

```matlab
list = ["Tea", "Coffee", "Juice", "Water"];
cost = [3 4 5 2];
k = menu("Pick a drink:", list);
switch k
    case 2
        c = find(cost == 2 * k);
    case 4
        c = sum(cost(cost > k));
    otherwise
        c = cost(k) + k;
end
switch list(k)
    case "Tea"
        c = c * 3;
    case "Juice"
        c = c - 6;
end
if cost(cost ~= c) > 2
    c = c + 100;
elseif c > 4
    c = -c;
end
fprintf("%d\n", c)
```

출력에 대한 설명으로 옳은 것을 고르시오.

① Coffee를 누를 때와 Juice를 누를 때의 출력은 같고, 두 경우 모두 마지막 `if` 블록(`c = c + 100`)이 실행된다.

② Tea를 누르면 `112`가 출력된다.

③ Water를 누르면 `3`이 출력된다.

④ Coffee를 누르면 `4`가 출력된다.

⑤ Juice를 누르면 `-102`가 출력된다.

---

## 문제 U08-05 (절 8.1·8.2 · 빈칸에 들어갈 코드)

학생 7명의 퀴즈 두 번 점수에서, **두 퀴즈 중 정확히 하나만 합격**(5점 이상이 합격)한 학생을 골라 학생 번호와 점수 차(`q1 − q2`)를 한 줄에 한 명씩 출력하려 한다. 8.2의 방법대로 pseudocode를 주석으로 먼저 쓰고, 그 사이에 코드를 채웠다.

```matlab
% Define vectors of scores for two quizzes
q1 = [7 3 9 5 8 2 4];
q2 = [4 6 9 1 8 7 3];
% Flag students who passed exactly one quiz
pass1 = (가);
% Find the student numbers and score differences of flagged students
id = find(pass1);
d = q1(pass1) - q2(pass1);
% Combine them into a chart
chart = (나);
% Display the chart
fprintf("#%d: %d\n", chart)
```

원하는 출력은 다음과 같다.

```
#1: 3
#2: -3
#4: 4
#6: -5
```

원하는 출력을 정확히 만드는 (가), (나)의 조합을 고르시오.

① (가) `q1 >= 5 | q2 >= 5`, (나) `[id; d]`

② (가) `xor(q1 >= 5, q2 >= 5)`, (나) `[id; d]'`

③ (가) `xor(q1 > 5, q2 > 5)`, (나) `[id; d]`

④ (가) `(q1 >= 5 | q2 >= 5) & ~(q1 >= 5 & q2 >= 5)`, (나) `[id; d]`

⑤ (가) `~(q1 >= 5 & q2 >= 5)`, (나) `[id; d]`

---

# Chapter 9 — Repetition Structures

## 문제 U09-01 (절 9.1 · 출력 고르기)

다음 코드의 출력을 고르시오.

```matlab
M = [2 7 1;
     6 3 8];
n = 0;
for c = M'
    n = n + 1;
    w = c(c > 2);
    fprintf("%d:", n)
    fprintf("%d,", w)
    fprintf("\n")
end
fprintf("%d %d\n", c, M(n+3))
```

①
```
1:2,7,
2:6,3,8,
6 3
8 1
```

②
```
1:7,
2:6,3,8,
6 3
```

③
```
1:7,
2:6,3,8,
6 3
8 3
```

④
```
1:7,
2:6,3,8,
6 3
8 1
```

⑤
```
1:7,
2:6,3,8,
8 1
```

---

## 문제 U09-02 (절 9.3 · 옳은 설명 고르기)

다음 코드와, 이 코드를 한 군데씩 고친 경우에 대한 설명으로 옳은 것을 고르시오. 각 보기는 원래 코드에서 그 보기가 말한 부분만 고친 것이다.

```matlab
v = [4 -1 6 0 -3 5 2];
k = 0;
s = 0;
c = 0;
while k < length(v)
    k = k + 1;
    if v(k) < 0
        continue
    end
    s = s + v(k);
    if s >= 10
        break
    end
    c = c + 1;
end
fprintf("%d %d %d\n", k, s, c)
```

① `continue`를 `break`로 바꾸면 출력은 `2 4 1`이다.

② `k = 0;`을 `k = 1;`로 바꾸고 `k = k + 1;` 줄을 loop의 맨 끝(`c = c + 1;` 다음)으로 옮기면, 출력은 원래 코드와 같다.

③ `s >= 10`을 `s > 10`으로 바꾸면 출력은 `6 15 2`이다.

④ `v`의 세 번째 원소 `6`을 `1`로 바꾸면 `break`가 한 번도 실행되지 않고 `while` 기준이 거짓이 되어 loop가 끝나며, 출력은 `7 12 5`이다.

⑤ `if v(k) < 0`부터 그에 짝지어진 `end`까지 세 줄을 통째로 지우면 음수도 `s`에 더해지므로 loop가 `k = 7`까지 모두 돌고, 출력은 `7 13 7`이다.

---

## 문제 U09-03 (절 9.5 · 빈칸에 들어갈 코드 고르기)

출력이 `4 3 0 | 7 1`이 되도록 빈칸에 들어갈 코드를 고르시오.

```matlab
A = [3 8 1 9;
     7 2 6 4;
     1 5 2 3];
[r, c] = size(A);
p = zeros(1, r);
cnt = 0;
for i = 1:r
    for j = ________
        cnt = cnt + 1;
        if A(i, j) > 5
            p(i) = j;
            break
        end
    end
end
fprintf("%d ", p)
fprintf("| %d %d\n", cnt, j)
```

① `1:c`

② `c:-1:i`

③ `i:c`

④ `1:i`

⑤ `c:-1:1`

---

## 문제 U09-04 (절 9.2 · 실행 후 변수 값 고르기)

다음 코드가 끝난 뒤 `n`, `x`, `length(r)`, `sum(r)`의 값으로 옳은 것을 고르시오.

```matlab
clear
x = [9 4 7];
n = 0;
while x > 2
    n = n + 1;
    k = rem(n - 1, 3) + 1;
    x(x > 5) = x(x > 5) - 3;
    x(k) = x(k) - 1;
    r(2*n) = x(k);
end
```

① `n = 4`, `x = [4 3 3]`, `length(r) = 8`, `sum(r) = 15`

② `n = 5`, `x = [4 2 3]`, `length(r) = 5`, `sum(r) = 17`

③ `n = 5`, `x = [4 2 3]`, `length(r) = 10`, `sum(r) = 17`

④ `n = 10`, `x = [2 1 1]`, `length(r) = 20`, `sum(r) = 26`

⑤ `n = 4`, `x = [4 3 3]`, `length(r) = 4`, `sum(r) = 15`

---

## 문제 U09-05 (절 9.4 · 같은 결과를 내는 코드 고르기)

다음 코드와 출력이 같은 코드를 고르시오.

```matlab
total = 0;
k = 0;
while 1
    k = k + 1;
    total = total + k^2;
    if total > 30
        break
    end
end
fprintf("%d %d\n", k, total)
```

①
```matlab
total = 0;
k = 0;
while total < 30
    k = k + 1;
    total = total + k^2;
end
fprintf("%d %d\n", k, total)
```

②
```matlab
total = 0;
k = 0;
while (total > 30) - 1
    k = k + 1;
    total = total + k^2;
end
fprintf("%d %d\n", k, total)
```

③
```matlab
total = 0;
k = 0;
while 1
    k = k + 1;
    if total > 30
        break
    end
    total = total + k^2;
end
fprintf("%d %d\n", k, total)
```

④
```matlab
total = 0;
k = 0;
while (total <= 30) - 1
    k = k + 1;
    total = total + k^2;
end
fprintf("%d %d\n", k, total)
```

⑤
```matlab
total = 0;
for k = 1:5
    if total > 30
        break
    end
    total = total + k^2;
end
fprintf("%d %d\n", k - 1, total)
```

---

# Chapter 10 — Matrix Algebra

## 문제 U10-01 (절 10.1.4 · 출력 고르기)

다음 코드를 실행했을 때 출력을 고르시오. (줄 끝의 공백은 무시한다.)

```matlab
A = [2 1; -1 0];
B = A;
for k = 2:3
    B = B*A;
end
D = B - A.^3;
idx = find(D' < 0);
fprintf("%d ", D(idx))
fprintf("\n")
```

① `-5 1 -1`

② `-4 -2 -2`

③ `-4 2 -2`

④ `-3 3 -3`

⑤ `-5 -1 -1`

---

## 문제 U10-02 (절 10.1.6·10.1.8 · 빈칸에 들어갈 코드)

다음 코드를 실행했을 때 `11 19 29`가 출력되도록 빈칸에 들어갈 코드를 고르시오. (줄 끝의 공백은 무시한다.)

```matlab
A = [2 1; 1 3];
d = zeros(1, 3);
for k = 1:3
    C = ________;
    d(k) = round(det(C));
end
fprintf("%d ", d)
fprintf("\n")
```

① `A + k`

② `A + k*eye(2)`

③ `A*k + eye(2)`

④ `A.*eye(2) + k*eye(2)`

⑤ `A + eye(2)^k`

---

## 문제 U10-03 (절 10.2.1 · 옳은 설명 고르기)

다음 코드를 실행한 뒤의 설명으로 옳은 것을 고르시오. (반올림 오차로 생기는 `1.0000`, `-0.0000` 같은 차이는 무시한다.)

```matlab
A = [3 1; 2 1];
B = [5 3; 4 1];
X = inv(A)*B;
Y = B*inv(A);
Z = (inv(A')*B')';
w = inv(A)*B(1,:)';
```

① `Z`는 `Y`와 같다.

② `X(:,1)`은 연립방정식 3x + y = 5, 2x + y = 3의 해 [x; y]이다.

③ `Y`는 `X`와 같다. 행렬과 그 역행렬의 곱은 순서와 무관하기 때문이다.

④ `w`는 `X(:,1)`과 같다.

⑤ `A*Y`는 `B`와 같다.

---

## 문제 U10-04 (절 10.1.2 · 출력 고르기)

다음 코드를 실행했을 때 일어나는 일로 옳은 것을 고르시오.

```matlab
u = [2 -1 3];                       % 1
v = [1 4 -2];                       % 2
M = u'*v;                           % 3
a = sum(M(3:3:end));                % 4
b = M(2, :)*v';                     % 5
c = dot(u, M(:, 3));                % 6
fprintf("%d %d %d\n", a, b, c)      % 7
```

① `-8 -21 -28`이 출력된다.

② `9 -32 -28`이 출력된다.

③ `-8 -32 -24`가 출력된다.

④ 6행에서 오류가 난다. `u`는 1×3 행 벡터, `M(:, 3)`은 3×1 열 벡터라서 `dot`의 두 인수 모양이 다르다.

⑤ `9 -21 -28`이 출력된다.

---

## 문제 U10-05 (절 10.2.2 · 빈칸에 들어갈 코드)

다음 코드를 실행했을 때 `3 11 -19`가 출력되도록 빈칸에 들어갈 코드를 고르시오.

```matlab
A = [2 1; 3 2];
x = [1; 1];
k = 0;
while abs(x(2)) < 10
    x = ________;
    k = k + 1;
end
fprintf("%d %d %d\n", k, round(x))
```

① `A*x`

② `A'\x`

③ `A'*x`

④ `A\x`

⑤ `(A\x)'`

---

# Chapter 11 — Other Kinds of Arrays

## 문제 U11-01 (절 11.9 · 출력 고르기)

`double('A')`는 `65`다. 다음 코드의 출력을 고르시오.

```matlab
c = {[6 1 8; 7 5 3], 'MAT', [2 4 9]};
c{4} = c{1}(c{3}(1), :);
c(5) = c(3);
c{3} = c{2}(2:3) - 'A';
s = 0;
for k = 1:length(c)
    s = s + c{k}(end);
end
r = c{1}(c{5}(1) + 1);
fprintf("%d %d %d\n", length(c), s, r)
```

① `5 118 8`

② `5 128 6`

③ 7행에서 오류. double 변수 `s`에 char 원소를 더할 수 없다.

④ `5 120 1`

⑤ `5 118 1`

---

## 문제 U11-02 (절 11.11 · 오류가 나는 줄·원인)

다음 코드를 위에서부터 실행할 때 **처음으로** 오류가 나는 줄과 그 원인을 고르시오.

```matlab
Name  = ["Ahn";"Baek";"Cho";"Dong"];                      % 1행
Score = [70; 85; 80; 95];                                  % 2행
T = table(Name, Score, 'VariableNames', ["Who","Pts"]);    % 3행
T.Pts(T.Pts < 80) = T.Pts(T.Pts < 80) + 10;                % 4행
T.Properties.RowNames = T.Who;                             % 5행
A = T(["Baek","Dong"], "Pts");                             % 6행
k = "G" + T.Pts/5;                                         % 7행
T.Properties.RowNames = k;                                 % 8행
B = T("Cho", "Score");                                     % 9행
```

① 3행. `'VariableNames'`에 넘기는 이름 배열은 cell array of char여야 하며 string array는 쓸 수 없다.

② 7행. string과 double은 더할 수 없다.

③ 9행. `T`에는 `Score`라는 이름의 열이 없다.

④ 8행. 새로 지정하려는 행 이름에 같은 값이 두 번 들어 있다.

⑤ 6행. 행 이름 배열과 열 이름을 함께 써서 table 일부를 꺼낼 수 없다.

---

## 문제 U11-03 (절 11.12 · 옳은 설명 고르기)

timetable `A`와 `B`는 다음과 같다(모두 같은 날의 시각).

| `A`의 행 시간 | `Temp` | `Hum` |
|---|---|---|
| 00:00 | 10 | 40 |
| 01:00 | 14 | 44 |
| 03:00 | 20 | 50 |
| 04:00 | 12 | 46 |

| `B`의 행 시간 | `Hum` | `Press` |
|---|---|---|
| 00:00 | 60 | 30 |
| 02:00 | 70 | 34 |
| 04:00 | 50 | 26 |

다음 코드를 실행한 뒤의 상태에 대한 설명으로 옳은 것을 고르시오.

```matlab
C = synchronize(A, B, 'union', 'linear');
D = synchronize(A, B);
```

① `size(C)`는 `5 5`이다.

② `sum(C.Hum_B(C.Temp > 15))`는 `130`이다.

③ `D`에 들어 있는 `NaN`은 모두 3개다.

④ `C.Hum_A(3)`은 `44`이다.

⑤ `D`에서 `Temp`가 `NaN`인 행의 `Hum_B` 값도 `NaN`이다.

---

## 문제 U11-04 (절 11.4 · 출력 고르기)

다음 코드의 출력을 고르시오.

```matlab
x = [6 -2 0 9 -5 4];
L = x > 0;
M = L + (x >= 0);
y = x(logical(M));
z = x(M + 1);
w = y(L(1:4));
x(~L) = x(~L) + 10;
fprintf("%d %d %d %d\n", sum(z), sum(w), sum(x), length(find(x)))
```

① `10 10 42 6`

② `0 10 42 6`

③ `10 15 42 6`

④ `10 10 32 5`

⑤ 5행에서 오류. 인덱스 벡터 `M + 1`에 같은 위치가 여러 번 들어 있다.

---

## 문제 U11-05 (절 11.7 · 옳은 설명 고르기)

2024년은 윤년이다. 다음 코드를 실행한 뒤의 상태에 대한 설명으로 옳은 것을 고르시오. (duration의 표시 형식은 슬라이드 기준이다.)

```matlab
DATE = [20240130; 20240201; 20240228; 20240301];
P = [3; 0; 5; 2];
d = datetime(DATE, 'ConvertFrom', 'yyyymmdd');
g1 = DATE(2:end) - DATE(1:end-1);
g2 = diff(d);
k = find(g1 > 50);
```

① `g1`은 `[2; 27; 2]`이다.

② `k`는 `[71; 73]`이다.

③ `g2(1)`과 `g2(3)`은 둘 다 `48:00:00`으로 표시된다.

④ `sum(P(k + 1))`은 `8`이다.

⑤ `g2(2)`는 `672:00:00`으로 표시된다.

---

# Chapter 12 — Symbolic Mathematics

## 문제 U12-01 (절 12.1·12.2.3 · 실행 후 변수 값)

다음 코드를 실행한 뒤 `v`의 값으로 옳은 것을 고르시오.

```matlab
syms f(x,z)
f(x,z) = 2*x^2 - z;
syms a b
h = f(b, a);
x = 3;
k = f(x, 1) + f(1, x);
z = 2*x + 1;
r = subs(h, [a, b], [z, x]);
v = double(k - r)
```

① `v = 5`

② `v = -79`

③ `v = 23`

④ `v = 7`

⑤ `x = 3`으로 `f`의 입력 변수 `x`가 double로 덮어써지므로, `f`는 더 이상 입력 두 개를 받는 symbolic function이 아니게 되어 `k` 줄에서 오류가 난다.

---

## 문제 U12-02 (절 12.4 · 출력 고르기)

다음 코드가 화면에 출력하는 내용으로 옳은 것을 고르시오. (0 °C = 273.15 K, 줄 끝의 공백은 무시한다.)

```matlab
u = symunit;
Tin  = 20*u.Celsius;
Tout = 45*u.Celsius;
dK = unitConvert(Tout - Tin, u.K);
aK = unitConvert(Tout, u.K, "Temperature", "Absolute");
[p, pu] = separateUnits(dK);
[q, qu] = separateUnits(aK);
r = double([p, q, q - p]);
fprintf("%.2f ", r(end:-1:2))
```

① `20.00 318.15`

② `318.15 293.15`

③ `293.15 318.15`

④ `293.00 318.00`

⑤ `20.00 45.00`

---

## 문제 U12-03 (절 12.6.2 · 옳은 설명 고르기)

다음 코드에 대한 설명으로 옳은 것을 고르시오.

```matlab
syms x(t)
eqn = diff(x,t,2) == 6*t;
Dx = diff(x);
s1 = dsolve(eqn);
s2 = dsolve(eqn, x(0) == 1, Dx(0) == -3);
s3 = dsolve(eqn, x(0) == 1, x(2) == 3);
v = double(subs(s2, t, [0 1 2 3]));
```

① `s2`는 `s1`에서 `t`의 계수를 `1`로, 상수항을 `-3`으로 정한 것과 수학적으로 같다.

② `s2`는 초기값 문제이고 `s3`은 경계값 문제이므로, `s2`와 `s3`은 수학적으로 서로 다른 함수다.

③ `v`는 `[1, -1, 3, 19]`를 담은 1×4 sym 배열이다.

④ `sum(v(v > 0))`은 `23`이고, `subs(diff(s3), t, 1)`은 `0`을 나타낸다.

⑤ `int(s2, 0, 3)`은 `v`의 원소 합과 같은 `22`를 나타낸다.

---

## 문제 U12-04 (절 12.2.2·12.5.2 · 실행 후 변수 값)

다음 코드를 실행한 뒤 `v`의 값으로 옳은 것을 고르시오.

```matlab
syms q x p
e1 = q + x + p == 11;
e2 = q == 2*p;
e3 = x - q == 1;
[A, B, C] = solve(e1, e2, e3);
syms t
f = A*x + B*t;
F = int(f, 1, C);
w = double(subs(F, t, [1 2 3]));
v = sum(w(w > w(1)))
```

① `v = 150`

② `v = 128`

③ `v = 37`

④ `v = 66`

⑤ `F`는 마지막에 선언한 `t`에 대해 적분되어 `x`가 남으므로, `w` 줄의 `double`에서 오류가 난다.

---

## 문제 U12-05 (절 12.5.1·12.7 · 옳은 설명 고르기)

다음 코드에 대한 설명으로 옳은 것을 고르시오.

```matlab
syms x
y = x^3 - 6*x^2;
d1 = diff(y);
d2 = diff(y, 2);
g = matlabFunction(d1);
h = matlabFunction(d2);
c = 1;
p = @(v) g(v) + c*h(v);
c = 3;
xs = -1:5;
m = p(xs) < 0 & h(xs) >= 0;
r = xs(m);
```

① `p`는 호출될 때의 `c`(= 3)를 쓰므로 `p(3)`은 양수가 되고, `r`은 `2` 하나뿐이다.

② `g`와 `h`는 symbolic 식 `d1`, `d2`에서 만들어졌으므로 `p(xs)`는 1×7 sym 배열이다. 그래도 `r`은 `[2 3]`이 된다.

③ `d2`는 `diff(d1)`과 같은 식 `6*x - 12`이고, `xs`의 원소 중 `h(xs) >= 0`을 만족하는 것은 3개다.

④ `matlabFunction`은 `d1`의 `^`와 `*`를 그대로 옮기므로, `g`에 1×7 배열을 넣는 `p(xs)`에서 오류가 난다.

⑤ `r`은 `[2 3]`이고, `sum(p(r))`은 −15다.

---

# Chapter 13 — Numerical Techniques

## 문제 U13-01 (절 13.1.3~13.1.4 · 실행 후 변수 값)

z는 두 독립 변수 x, y에 따라 정해지는 값이다. y는 z의 행(`y(i)`가 `z(i,:)`에 대응), x는 z의 열(`x(j)`가 `z(:,j)`에 대응)에 맞춰져 있다. 다음 코드를 실행한 뒤 `r`의 값으로 옳은 것을 고르시오.

```matlab
y = [0 4];
x = [1 2 3];
z = [ 2 10 18
     10  2  6];
w = interp1(y, z, [1 3]);
[m, k] = max(w(:));
e = interp1(x, w(2,:), 4, 'linear', 'extrap');
s = sum(w(w > 8));
r = [k, e, s]
```

① `[3 14 24]`

② `[5 9 24]`

③ `[5 14 40]`

④ `[5 14 24]`

⑤ `[6 22 24]`

---

## 문제 U13-02 (절 13.4~13.5 · 같은 결과를 내는 코드)

속도 `v`(m/s)를 2초마다 측정했다. 다음 코드의 `p`와 **같은 값**을 내는 코드를 고르시오.

```matlab
t = 0:2:8;
v = [0 6 8 14 12];
a = gradient(v, t);
D = trapz(t, v);
p = [a(1) + a(end), D]
```

①
```matlab
fd = diff(v)./diff(t);
p = [fd(1) + fd(end), 2*sum(v)]
```

②
```matlab
g = gradient(v);
p = [(g(1) + g(end))/2, trapz(v)]
```

③
```matlab
c = (v(3:end) - v(1:end-2))./(t(3:end) - t(1:end-2));
p = [c(1) + c(end), sum(diff(t).*(v(1:end-1) + v(2:end))/2)]
```

④
```matlab
a = gradient(v, t);
p = [a(1) + a(end), trapz(v, t)]
```

⑤
```matlab
fd = diff(v)./diff(t);
p = [fd(1) + fd(end), sum(diff(t).*(v(1:end-1) + v(2:end))/2)]
```

---

## 문제 U13-03 (절 13.6~13.6.1 · 옳은 설명 고르기)

다음 스크립트에 대한 설명으로 옳은 것을 고르시오. `rates`는 스크립트 맨 끝의 local function이다.

```matlab
c = 2;                                      % 1번 줄
g = @(t,y) [y(2) - c*t; -y(1)];             % 2번 줄
c = 10;                                     % 3번 줄
h = @rates;                                 % 4번 줄
d1 = g(1, [3; 4]);                          % 5번 줄
d2 = h(1, [3; 4]);                          % 6번 줄
[t, y] = ode45(h, [1 3], [3 4]);            % 7번 줄
r = size(y, 2) + t(1);                      % 8번 줄

function dy = rates(t, y)
dy(1) = y(2) - 2*t;
dy(2) = -y(1);
dy = [dy(1); dy(2)];
end
```

① `d1`과 `d2`는 둘 다 `[2; -3]`인 2×1 열벡터이고, `r`은 3이다.

② `g`는 `c`가 10으로 바뀐 뒤에 호출되므로 `d1`은 `[-6; -3]`이고, `d2`와 다르다.

③ `h`는 이름 있는 함수 `rates`를 가리키므로 7번 줄은 `ode45(@h, [1 3], [3 4])`로 써야 하며, 지금 코드는 7번 줄에서 오류가 난다.

④ `rates` 안에서 `dy(1)`, `dy(2)`를 차례로 채운 `dy`는 행벡터이고, 마지막 줄 `dy = [dy(1); dy(2)];`도 행벡터를 그대로 두므로 7번 줄에서 오류가 난다.

⑤ `ode45`는 초기 조건 `[3 4]`를 t = 0에서의 값으로 보므로 `t(1)`은 0이고, `r`은 2다.

---

## 문제 U13-04 (절 13.2.3~13.2.4 · 실행 후 변수 값)

다음 코드를 실행한 뒤 `r`의 값으로 옳은 것을 고르시오(소수 자릿수 표시는 무시한다).

```matlab
x = [1 2 4];
y = [2 3 11];
p = round(polyfit(x, y, 2));
t = [0 3 5];
f = polyval(p, t);
g = interp1(x, y, t, 'linear', 'extrap');
d = f - g;
k = find(d < 0);
r = [p(end), d, k]
```

① `[1 2 -1 3 2]`

② `[3 4 -1 4 2]`

③ `[3 2 -1 3 2]`

④ `[3 2 -1 3 -1]`

⑤ `[1 2 -1 3 -1]`

---

## 문제 U13-05 (절 13.4.1~13.4.2 · 옳은 설명 고르기)

간격이 고르지 않은 시각 `t`에서 `y`를 측정했다. `w`는 기울기를 막대그래프 `bar(w, s)`로 그릴 때 x 위치로 쓰려고 만든 값이다. 다음 코드에 대한 설명으로 옳은 것을 고르시오.

```matlab
t = [0 1 3 4 7];                 % 1번 줄
y = [2 5 9 15 12];               % 2번 줄
s = diff(y)./diff(t);            % 3번 줄
fd = s;                          % 4번 줄
fd(length(t)) = NaN;             % 5번 줄
bd = [NaN, s];                   % 6번 줄
m = (fd + bd)/2;                 % 7번 줄
[mx, k] = max(s);                % 8번 줄
w = t(1:end-1) + diff(t)/2;      % 9번 줄
```

① `m(2:4)`는 `[2.5 4 2.5]`이고, 이것은 안쪽 세 점의 central difference 근사 `(y(3:end) - y(1:end-2))./(t(3:end) - t(1:end-2))`와 같다.

② `fd`와 `bd`에는 같은 네 숫자가 한 칸 밀려 들어 있고, `w(k)`는 `3.5`이며, `m(2:4)`의 합은 `9`다.

③ 5번 줄은 `fd`의 마지막 원소 `-1`을 `NaN`으로 바꾼다. 그래서 `fd`는 1×4로 남고, 7번 줄에서 `fd`와 `bd`의 크기가 달라 오류가 난다.

④ `w`는 `[0.5 1.5 2.5 3.5]`이고, 최대 기울기가 있는 구간의 가운데 `w(k)`는 `2.5`다.

⑤ `m`의 양 끝은 `NaN`이지만 `sum`은 `NaN`을 건너뛰고 더하므로 `sum(m)`은 `9`다.

---
