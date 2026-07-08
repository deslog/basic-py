"""
점프투파이썬 6장 | 파이썬 프로그래밍, 어떻게 할까?
출처: https://wikidocs.net/book/1

이 장은 실제 파이썬 프로그래밍 시 자주 사용하는 패턴과
도구들을 다룹니다. (자료구조 활용, 함수형 패턴, 표준 라이브러리)

학습 포인트:
  - 자료구조를 실전에 맞게 활용하는 방법
  - 함수형 프로그래밍 기초 (map, filter, sorted)
  - collections, itertools 등 유용한 표준 라이브러리
  - 프로그램 작성 흐름과 설계 사고
"""

from collections import defaultdict, Counter, OrderedDict, deque
from functools import reduce, partial
import itertools

# ============================================================
# 1. 자료구조 실전 활용
# ============================================================

# --- defaultdict: 키가 없어도 기본값 자동 생성 ---
# 단어 빈도 계산
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
freq = defaultdict(int)
for word in words:
    freq[word] += 1
print(dict(freq))  # {'apple': 3, 'banana': 2, 'cherry': 1}

# 그룹핑: 이름 첫 글자로 분류
names_list = ["Alice", "Bob", "Anna", "Charlie", "Betty"]
grouped = defaultdict(list)
for n in names_list:
    grouped[n[0]].append(n)
print(dict(grouped))  # {'A': ['Alice', 'Anna'], 'B': ['Bob', 'Betty'], ...}

# --- Counter: 빈도수 특화 딕셔너리 ---
c = Counter(words)
print(c.most_common(2))  # 가장 많은 2개: [('apple', 3), ('banana', 2)]
c2 = Counter(["banana", "cherry", "date"])
print(c + c2)  # Counter 합산

# --- deque: 양방향 큐 (리스트보다 앞/뒤 삽입 성능 좋음) ---
dq = deque([1, 2, 3])
dq.appendleft(0)   # 앞에 추가
dq.append(4)       # 뒤에 추가
dq.popleft()       # 앞에서 제거
print(list(dq))    # [1, 2, 3, 4]

# maxlen으로 크기 제한 (슬라이딩 윈도우에 유용)
sliding = deque(maxlen=3)
for i in range(5):
    sliding.append(i)
print(list(sliding))  # [2, 3, 4]

# ============================================================
# 2. 함수형 프로그래밍 패턴
# ============================================================

# --- map: 각 요소에 함수 적용 ---
nums = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, nums))       # [2, 4, 6, 8, 10]
strs    = list(map(str, nums))                   # ['1', '2', '3', '4', '5']

# --- filter: 조건을 만족하는 요소만 ---
evens = list(filter(lambda x: x % 2 == 0, nums)) # [2, 4]

# --- sorted + key: 정렬 기준 커스터마이즈 ---
students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob",   "score": 92},
    {"name": "Carol", "score": 78},
]
by_score  = sorted(students, key=lambda s: s["score"], reverse=True)
by_name   = sorted(students, key=lambda s: s["name"])

# 다중 기준 정렬 (score 내림차순 → name 오름차순)
multi_sort = sorted(students, key=lambda s: (-s["score"], s["name"]))

# --- reduce: 누적 연산 ---
product = reduce(lambda x, y: x * y, nums)  # 1*2*3*4*5 = 120

# --- partial: 인수를 미리 고정한 새 함수 생성 ---
def power(base, exp):
    return base ** exp

square  = partial(power, exp=2)   # exp=2 고정
cube    = partial(power, exp=3)   # exp=3 고정
print(square(5), cube(3))         # 25  27

# ============================================================
# 3. itertools - 반복자 조합 도구
# ============================================================

# --- chain: 여러 이터러블을 하나로 연결 ---
combined = list(itertools.chain([1, 2], [3, 4], [5]))
# [1, 2, 3, 4, 5]

# --- combinations: 조합 (순서 무관) ---
combs = list(itertools.combinations("ABC", 2))
# [('A','B'), ('A','C'), ('B','C')]

# --- permutations: 순열 (순서 있음) ---
perms = list(itertools.permutations([1, 2, 3], 2))

# --- product: 카르테시안 곱 ---
matrix = list(itertools.product([0, 1], repeat=2))
# [(0,0), (0,1), (1,0), (1,1)]

# --- groupby: 연속된 같은 값 그룹화 (정렬 필요) ---
data = sorted([("A", 1), ("B", 2), ("A", 3)], key=lambda x: x[0])
for key, group in itertools.groupby(data, key=lambda x: x[0]):
    print(key, list(group))

# --- islice: 이터러블에서 일부만 가져오기 ---
first_five = list(itertools.islice(range(100), 5))  # [0, 1, 2, 3, 4]

# ============================================================
# 4. 프로그램 설계 패턴
# ============================================================

# --- 딕셔너리로 switch-case 대체 ---
def handle_add(a, b): return a + b
def handle_sub(a, b): return a - b
def handle_mul(a, b): return a * b

operations = {
    "+": handle_add,
    "-": handle_sub,
    "*": handle_mul,
}

def calculate(op: str, a: float, b: float) -> float:
    if op not in operations:
        raise ValueError(f"지원하지 않는 연산자: {op}")
    return operations[op](a, b)

print(calculate("+", 3, 4))  # 7

# --- 데이터 파이프라인 패턴 ---
# 순차적으로 데이터를 변환하는 패턴
def pipeline(*funcs):
    """여러 함수를 순차적으로 적용하는 파이프라인 생성"""
    def apply(data):
        result = data
        for f in funcs:
            result = f(result)
        return result
    return apply

# 예: 텍스트 정제 파이프라인
clean_text = pipeline(
    str.strip,
    str.lower,
    lambda s: s.replace("  ", " "),
)
print(clean_text("  Hello  World  "))  # "hello  world"

# ============================================================
# 5. 자주 쓰는 표준 라이브러리 패턴
# ============================================================

import json
import os
from pathlib import Path
from datetime import datetime, timedelta

# --- JSON 처리 ---
data_dict = {"name": "홍길동", "scores": [90, 85, 92]}
json_str  = json.dumps(data_dict, ensure_ascii=False, indent=2)
restored  = json.loads(json_str)
print(restored["name"])

# --- pathlib: 경로 조작 (os.path 보다 직관적) ---
p = Path(".")
py_files = list(p.glob("*.py"))  # 현재 디렉터리의 .py 파일 목록

# --- datetime: 날짜/시간 ---
now      = datetime.now()
tomorrow = now + timedelta(days=1)
formatted = now.strftime("%Y-%m-%d")

# ============================================================
# 학습 가이드
# ============================================================
"""
[6장 학습 포인트]

1. 자료구조 선택 기준
   - 순서 O + 중복 O → 리스트 (list)
   - 순서 X + 중복 X → 집합 (set)
   - 키-값 쌍      → 딕셔너리 (dict)
   - 빈도 계산     → Counter
   - 그룹화/누락키 → defaultdict

2. 함수형 패턴은 데이터 처리 파이프라인에서 강력함
   → 특히 AI/ML 전처리에서 map/filter/sorted 많이 사용

3. itertools는 조합론적 작업(탐색, 생성)에 필수
   → 온톨로지 관계 탐색, 그래프 순회 시 활용

4. 실전 설계 팁
   - 딕셔너리로 분기 처리 (if-elif 대신)
   - 파이프라인 패턴으로 데이터 변환 체계화
"""

if __name__ == "__main__":
    print("=== 6장: 파이썬 프로그래밍 패턴 ===")
    print(calculate("+", 10, 5))
    print(c.most_common(2))
