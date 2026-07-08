"""
점프투파이썬 1~5장 퀵 요약
출처: https://wikidocs.net/book/1

학습 순서:
  1. 자료형 (숫자, 문자열, 리스트, 튜플, 딕셔너리, 집합)
  2. 제어문 (if, while, for)
  3. 함수, 입출력, 파일
  4. 클래스, 모듈, 패키지, 예외처리, 내장함수
"""

# ============================================================
# 1장 | 파이썬 기초
# ============================================================

# 파이썬: 1991년 귀도 반 로섬 개발. 인터프리터 언어.
# 특징: 간결한 문법, 들여쓰기로 블록 구분, 동적 타이핑

# ============================================================
# 2장 | 자료형 (Data Types)
# ============================================================

# --- 숫자형 ---
a = 10          # 정수(int)
b = 3.14        # 실수(float)
c = 2 + 3j      # 복소수(complex)

print(10 // 3)  # 정수 나눗셈 → 3
print(10 % 3)   # 나머지    → 1
print(2 ** 10)  # 거듭제곱  → 1024

# --- 문자열 ---
s = "Hello, Python!"
print(s[0])       # 인덱싱: 'H'
print(s[0:5])     # 슬라이싱: 'Hello'
print(s.upper())  # 대문자
print(s.replace("Python", "World"))
print(s.split(","))  # → ['Hello', ' Python!']

# f-string (파이썬 3.6+)
name, age = "홍길동", 30
print(f"{name}의 나이는 {age}세입니다.")

# --- 리스트 ---
lst = [1, 2, 3, "apple", True]
lst.append(4)      # 추가
lst.insert(1, 10)  # 1번 인덱스에 10 삽입
lst.remove(10)     # 10 제거
# sort()는 동일 타입이어야 함 (int끼리만)
lst2_nums = [3, 1, 4, 1, 5, 9]
lst2_nums.sort()   # [1, 1, 3, 4, 5, 9]
lst2 = [1, 2, 3]
print(lst2[-1])    # 마지막 요소: 3
print(lst2[1:])    # 슬라이싱: [2, 3]

# 리스트 컴프리헨션
squares = [x**2 for x in range(1, 6)]          # [1, 4, 9, 16, 25]
even_sq = [x**2 for x in range(10) if x % 2 == 0]

# --- 튜플 ---
t = (1, 2, 3)   # 불변(immutable)
t2 = 1, 2, 3   # 괄호 생략 가능
a, b, c = t    # 튜플 언패킹

# --- 딕셔너리 ---
person = {"name": "홍길동", "age": 30, "job": "개발자"}
person["email"] = "hong@example.com"  # 추가
print(person.get("phone", "없음"))     # 키 없으면 기본값 반환
del person["job"]

for key, value in person.items():
    print(f"{key}: {value}")

# 딕셔너리 컴프리헨션
squared = {x: x**2 for x in range(5)}

# --- 집합 (Set) ---
s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}
print(s1 & s2)  # 교집합: {3, 4}
print(s1 | s2)  # 합집합: {1, 2, 3, 4, 5, 6}
print(s1 - s2)  # 차집합: {1, 2}

# --- 불(Boolean) ---
print(bool(0), bool(""), bool([]))  # False, False, False
print(bool(1), bool("hi"), bool([1]))  # True, True, True

# ============================================================
# 3장 | 제어문
# ============================================================

# --- if 문 ---
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C"

# 조건부 표현식 (삼항 연산자)
result = "합격" if score >= 60 else "불합격"

# --- while 문 ---
count = 0
while count < 5:
    print(count, end=" ")
    count += 1
# break / continue 사용 가능

# --- for 문 ---
fruits = ["apple", "banana", "cherry"]
for i, fruit in enumerate(fruits, 1):  # enumerate: 인덱스+값
    print(f"{i}. {fruit}")

# zip: 두 리스트 동시 순회
names = ["Alice", "Bob"]
scores_list = [95, 87]
for name, sc in zip(names, scores_list):
    print(f"{name}: {sc}")

# range
for i in range(0, 10, 2):  # 0, 2, 4, 6, 8
    pass

# for-else: break 없이 끝나면 else 실행
for i in range(5):
    if i == 10:
        break
else:
    print("정상 종료")

# ============================================================
# 4장 | 함수, 입출력, 파일
# ============================================================

# --- 함수 ---
def greet(name: str, msg: str = "안녕하세요") -> str:
    """간단한 인사 함수"""
    return f"{msg}, {name}님!"

# *args: 가변 위치 인수 (튜플로 받음)
def add_all(*args):
    return sum(args)

# **kwargs: 가변 키워드 인수 (딕셔너리로 받음)
def print_info(**kwargs):
    for k, v in kwargs.items():
        print(f"  {k} = {v}")

print_info(name="홍길동", age=30)

# 람다(lambda): 익명 함수
square = lambda x: x**2
sorted_list = sorted([(1, "b"), (2, "a")], key=lambda x: x[1])

# --- 사용자 입출력 ---
# user_input = input("이름: ")  # 실행 시 입력 대기

# print 옵션
print("a", "b", "c", sep="-", end="!\n")  # a-b-c!

# --- 파일 ---
# 쓰기
with open("sample.txt", "w", encoding="utf-8") as f:
    f.write("첫 번째 줄\n")
    f.writelines(["두 번째\n", "세 번째\n"])

# 읽기
with open("sample.txt", "r", encoding="utf-8") as f:
    content = f.read()
    # 또는: lines = f.readlines()  → 리스트 반환

# ============================================================
# 5장 | 파이썬 날개 달기
# ============================================================

# --- 클래스 ---
class Animal:
    """동물 기본 클래스"""
    kind = "동물"  # 클래스 변수

    def __init__(self, name: str, age: int):
        self.name = name  # 인스턴스 변수
        self.age = age

    def __str__(self):
        return f"{self.kind}: {self.name}({self.age}살)"

    def speak(self) -> str:
        raise NotImplementedError("서브클래스에서 구현하세요")

class Dog(Animal):
    """Dog 클래스 - Animal 상속"""
    kind = "개"

    def speak(self) -> str:
        return f"{self.name}: 멍멍!"

    @classmethod
    def create(cls, name: str) -> "Dog":
        """클래스 메서드: 대체 생성자"""
        return cls(name, 0)

    @staticmethod
    def is_domestic() -> bool:
        """스태틱 메서드: 인스턴스/클래스 무관"""
        return True

dog = Dog("백구", 3)
print(dog)          # __str__ 호출
print(dog.speak())

# --- 모듈 ---
import os
import sys

print(os.getcwd())       # 현재 디렉터리
print(sys.version)       # 파이썬 버전

# from 모듈 import 함수
from datetime import datetime
now = datetime.now()
print(now.strftime("%Y-%m-%d %H:%M:%S"))

# if __name__ == "__main__": 패턴
# → 이 파일을 직접 실행할 때만 아래 코드 실행 (import 시 미실행)

# --- 패키지 ---
# 패키지: 여러 모듈을 담는 디렉터리 (__init__.py 필요)
# 예: from mypackage.utils import helper_func

# --- 예외 처리 ---
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"오류 발생: {e}")
except (TypeError, ValueError) as e:
    print(f"타입/값 오류: {e}")
else:
    print("오류 없이 실행됨")   # 예외 없을 때 실행
finally:
    print("항상 실행됨")        # 예외 여부 무관

# 예외 직접 발생
def divide(a, b):
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다")
    return a / b

# 사용자 정의 예외
class MyError(Exception):
    def __init__(self, msg):
        super().__init__(msg)
        self.msg = msg

# --- 유용한 내장 함수 ---
print(abs(-7))          # 절댓값: 7
print(all([1, 2, 3]))   # 모두 참인가: True
print(any([0, 0, 1]))   # 하나라도 참인가: True
print(divmod(10, 3))    # (몫, 나머지): (3, 1)
print(isinstance(1, int))  # 타입 확인: True
print(len([1, 2, 3]))   # 길이: 3
print(max([3, 1, 4]))   # 최댓값: 4
print(min([3, 1, 4]))   # 최솟값: 1
print(sorted([3, 1, 2], reverse=True))  # 정렬: [3, 2, 1]
print(list(map(str, [1, 2, 3])))         # ['1', '2', '3']
print(list(filter(lambda x: x > 2, [1, 2, 3, 4])))  # [3, 4]
print(list(zip([1, 2], ["a", "b"])))    # [(1,'a'), (2,'b')]

# --- 외부 라이브러리 설치 ---
# pip install requests
# import requests
# response = requests.get("https://example.com")

# ============================================================
# 학습 가이드
# ============================================================
"""
[단계별 학습 방법]

1단계 (1~2장): 대화형 인터프리터(python3)에서 자료형 직접 입력해보기
   → 리스트, 딕셔너리를 자유자재로 다룰 수 있을 때까지 반복

2단계 (3장): 제어문 패턴 암기
   → for + enumerate, zip, range 조합 익히기
   → 리스트 컴프리헨션으로 코드 줄이기 연습

3단계 (4장): 함수 설계 연습
   → *args, **kwargs 언제 쓰는지 이해
   → 파일 읽기/쓰기 with open 패턴 익히기

4단계 (5장): 클래스 설계
   → 상속, 오버라이딩 연습
   → try/except로 안전한 코드 작성 습관
   → 모듈화: 코드를 .py 파일로 분리하는 연습

[핵심 포인트]
- 들여쓰기(4칸)로 블록 구분
- 변수에 타입 지정 없이 바로 사용
- 리스트/딕셔너리 컴프리헨션 적극 활용
- with 구문으로 파일/리소스 자동 닫기
"""

if __name__ == "__main__":
    print("=== 기초 문법 요약 파일 실행 ===")
    dog = Dog("백구", 3)
    print(dog.speak())
