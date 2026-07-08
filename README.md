# Python 기초 학습 자료 - 점프투파이썬 기반

이 레포지토리는 **위키독스의 "[점프투파이썬](https://wikidocs.net/book/1)"** 자료를 기반으로 Jupyter Notebook 형태로 재구성한 학습 자료입니다.

## 📚 목차

### 1-5장: 기초 (ch01_to_05_basics.ipynb)
- 파이썬 기초 개념
- 자료형 (숫자, 문자열, 리스트, 튜플, 딕셔너리, 집합)
- 제어문 (if, while, for)
- 함수, 입출력, 파일
- 클래스, 모듈, 예외 처리

### 6장: 실전 패턴 (ch06_practical_patterns.ipynb)
- 자료구조 실전 활용 (defaultdict, Counter, deque)
- 함수형 프로그래밍 (map, filter, sorted, reduce)
- itertools 모듈
- 프로그램 설계 패턴
- 표준 라이브러리 활용

### 7-1장: 유니코드와 인코딩 (ch07_1_unicode.ipynb)
- 문자 셋의 역사 (ASCII → 유니코드)
- encode / decode 원리
- 파일 입출력과 인코딩
- 다국어 텍스트 처리

### 7-2장: 클로저와 데코레이터 (ch07_2_closure_decorator.ipynb)
- 클로저 (Closure) 개념과 활용
- 데코레이터 기초
- 매개변수 있는 데코레이터 (팩토리 패턴)
- 캐싱 데코레이터
- 클래스 기반 데코레이터

### 7-3장: 이터레이터와 제너레이터 (ch07_3_iterator_generator.ipynb)
- iterable vs iterator 차이
- 커스텀 이터레이터 클래스
- 제너레이터 함수 (yield)
- 제너레이터 표현식
- yield from 및 send() 활용

### 7-4장: 타입 어노테이션 (ch07_4_type_annotation.ipynb)
- 기본 타입 어노테이션
- typing 모듈 (Optional, Union, Callable 등)
- TypeVar와 Generic
- Protocol과 구조적 타이핑
- dataclass와 추상 클래스

### 8장: 정규표현식 (ch08_regex.ipynb)
- 정규표현식 기본 메타 문자
- re 모듈 주요 함수
- 컴파일 옵션
- 그루핑과 이름 붙이기
- greedy vs non-greedy
- 실전 패턴 모음

### 응용: 온톨로지 개발 (ontology_iterator_decorator_example.ipynb)
- 온톨로지 데이터 구조
- 데코레이터를 활용한 횡단 관심사 구현
- 이터레이터를 활용한 그래프 탐색
- 제너레이터를 활용한 대용량 데이터 처리
- 온톨로지 → AI 학습 데이터 변환 파이프라인

## 🎯 학습 특징

### 인터랙티브 학습
- 각 개념별로 **실행 가능한 코드 예제** 제공
- 바로 Jupyter Notebook에서 실행하며 학습 가능
- 출력 결과를 즉시 확인 가능

### 실전 중심
- 이론뿐 아니라 **실제 사용 패턴** 강조
- AI/ML 데이터 전처리, 온톨로지 개발 등 실전 예제 포함
- 성능 최적화 팁 제공

### 점진적 심화
- 기초(1-5장) → 실전(6장) → 고급(7-8장)
- 각 장이 독립적이면서도 연계된 구조
- 응용 예제로 모든 개념 통합

## 🚀 사용 방법

### 1. 필수 환경
- Python 3.8 이상
- Jupyter Notebook 또는 JupyterLab

### 2. 설치
```bash
pip install jupyter numpy pandas
```

### 3. 실행
```bash
jupyter notebook
# 또는
jupyter lab
```

### 4. 각 notebook 파일 선택하여 실행

## 📖 학습 순서

**초급자 추천 순서:**
1. ch01_to_05_basics.ipynb (기초 개념 이해)
2. ch06_practical_patterns.ipynb (실전 패턴 학습)
3. 나머지는 관심 있는 분야부터 선택

**심화 학습 순서:**
1. ch07_1_unicode.ipynb (문자 처리)
2. ch07_2_closure_decorator.ipynb (고급 함수)
3. ch07_3_iterator_generator.ipynb (스트리밍 처리)
4. ch07_4_type_annotation.ipynb (타입 안전)
5. ch08_regex.ipynb (텍스트 처리)
6. ontology_iterator_decorator_example.ipynb (통합 응용)

## 📝 핵심 학습 포인트

### 자료형과 제어문
- 파이썬의 동적 타이핑과 들여쓰기 기반 문법
- 리스트 컴프리헨션으로 코드 간결화

### 함수와 클래스
- *args, **kwargs로 유연한 함수 설계
- 상속과 오버라이딩을 통한 확장성

### 함수형 프로그래밍
- map, filter, reduce로 데이터 처리
- lambda와 고차 함수 활용

### 고급 패턴
- **클로저**: 상태를 "기억"하는 함수
- **데코레이터**: 함수 수정 없이 기능 추가
- **이터레이터/제너레이터**: 메모리 효율적인 대용량 처리

### 실전 활용
- 유니코드 처리로 다국어 지원
- 타입 어노테이션으로 코드 품질 향상
- 정규표현식으로 텍스트 자동 처리
- 온톨로지/지식그래프 구축

## 🔗 출처 및 참고

- **원본 자료**: [위키독스 - 점프투파이썬](https://wikidocs.net/book/1)
  - 저자: 박응용
  - 라이선스: 크리에이티브 커먼즈(CC BY-NC)

- **추가 응용 예제**: 온톨로지/데이터 모델링
  - OWL/RDF 개념 기반
  - SPARQL 패턴 응용

## 📄 라이선스

이 자료는 위키독스의 "점프투파이썬" 자료를 기반으로 재구성되었으며,
[크리에이티브 커먼즈 BY-NC 라이선스](https://creativecommons.org/licenses/by-nc/3.0/deed.ko)를 따릅니다.

## 💡 학습 팁

1. **코드 직접 작성**: 예제를 보고 직접 타이핑해서 실행해보세요
2. **변수 검사**: 각 단계에서 변수 값을 출력해서 변화를 관찰하세요
3. **실습 문제**: 각 notebook 마지막의 연습 문제를 풀어보세요
4. **연결고리 찾기**: 각 장의 개념들이 어떻게 연결되는지 파악하세요

## 🎓 이 자료로 배울 수 있는 것

✅ Python 언어의 기본 문법과 개념  
✅ 함수형 프로그래밍과 객체지향의 개념  
✅ 대용량 데이터 처리의 효율적인 방법  
✅ 타입 안전성과 코드 품질 향상  
✅ 온톨로지/지식그래프 개발의 실전 기술  
✅ 데이터 과학 및 AI/ML 전처리 기법  

---

**Happy Learning! 🚀**

마지막 업데이트: 2026년 7월 9일
