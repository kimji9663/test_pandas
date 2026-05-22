import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Series 클래스
s = pd.Series([12356784, 5437689, 3440451, 2805246], index=['서울', '부산', '인천', '대구'])
print(s)

# Series.index 속성 : 인덱스 라벨 확인
print(s.index) # index=['서울', '부산', '인천', '대구']

# Series.values 속성 : 저장된 데이터 확인
print(s.values) # [12356784, 5437689, 3440451, 2805246]

# Series.name 속성 : 시리즈에 이름을 붙일 수 있다
# index.name 속성 : 시리즈의 인덱스에도 이름을 붙일 수 있다.
s.name = '인구'
s.index.name = '도시'
print(s)

# 시리즈의 연산
# numpy의 배열 벡터화 연산을 Series에도 사용할 수 있다.
# 단, 시리즈의 값(values, data)에만 연산이 허용됨 (인덱스라벨은 연산 불가)

# 예) 인구 숫자를 백만단위로 만들기 위해 시리즈 객체에 1000000 나누기 연산
print(s / 1000000) # data만 연산 가능

# 시리즈 인덱싱
# numpy의 배열처럼 인덱싱 가능함 : 시리즈변수[인덱스순번] 대신에 시리즈변수.iloc[순번]
# 인덱싱시에 인덱스라벨을 이용 : 시리즈변수['라벨'] or 시리즈변수.iloc['라벨']
# print(s[1])
print(s.iloc[1]) # 5437689
print(s['부산']) # 5437689
print(s.부산) # 5437689 같은 결과
print(s.iloc[1], s.loc['부산'], s['부산'], s.부산) # 5437689

# 인덱서(배열 인덱싱)를 이용하면, 배열 순서를 바꾸거나 특정 데이터들을 선택할 수 있음
# 시리즈변수.iloc[[순서나열리스트]], 시리즈변수.loc[[라벨나열리스트]] 작성 순서대로 값을 뽑아낼 수 있다.
print(s.iloc[[0, 3, 1]])
'''
도시
서울    12356784
대구     2805246
부산     5437689
Name: 인구, dtype: int64
'''

print(s.loc[['서울', '대구', '부산']]) # 시리즈로 리턴

# 조건부 인덱싱도 가능
# data에 조건값이 만족되는 인덱스만 추출
print(s[(300e4 < s) & (s < 500e4)])
'''
도시
인천    3440451
Name: 인구, dtype: int64
'''

# 슬라이싱
print(s[1:3]) # index1 ~ index3-1 슬라이싱으로 할 경우 끝값 제외
'''
도시
부산    5437689
인천    3440451
Name: 인구, dtype: int64
'''

print(s['부산':'대구']) # 라벨로 할 경우 끝값이 포함됨
'''
도시
부산    5437689
인천    3440451
대구    2805246
Name: 인구, dtype: int64
'''

# 시리즈와 딕셔너리(사전) 자료형
# 시리즈의 인덱스 라벨이 딕셔너리의 키(key)에 해당됨
# 딕셔너리에서 in과 items() 함수를 시리즈에도 사용할 수 있음 => 인덱스라벨(key), 값(value)
print('서울' in s) # True

print(s.items()) # <zip object at 0x00000242C3ACEAC0>

# key와 value 값을 하나씩 꺼낸다.
for k, v in s.items():
    print('%s = %d' % (k, v)) # %s는 string, %d는 decimal. key와 value가 각각 담긴다

# 딕셔너리 객체를 시리즈로 변환할 수도 있다.
dict = {'서울':12356784, '부산':5437689, '인천':3440451, '대구':2805246}
print(dict)

s2 = pd.Series(dict)
print(s2) # key가 인덱스 라벨이 됨
s2.name = '2025년 인구'
s2.index.name = '도시'
print(s2) 

# 딕셔너리의 값들을 원하는 순서대로 시리즈로 생성되게 하려면, index 속성을 이용함
# 키에 대한 재배치 용도로 인덱스 라벨을 지정할 수 있음
s3 = pd.Series(dict, index=['부산', '대구', '인천', '서울'])
print(s3) # key가 인덱스 라벨이 됨

# 시리즈와 시리즈를 연산할 때
s4 = s- s2 # 같은 인덱스 라벨 까리만 계산 가능
print(s4) # 두 시리즈에 인덱스 라벨이 일치하지 않는 값은 NaN 처리됨

print(s.values - s2.values) # s[0] - s2[0] .... => [0 0 0 0]

# Series.notnull()
# 대구와 대전은 두 시리즈에 모두 존재하지 않기 때문에 계산 불가능. NaN 표시
# NaN은 float자료형에서만 표현이 됨
# 계산 결과에서 NaN이 아닌 값들만 구하려면 notnull() 메소드 사용하면 됨
print(s4.notnull())
print(s4[s4.notnull()])


# 인구 증가율을 계산한다면
s5 = (s - s2) / s2 * 100
s5 = s5[s5.notnull()]
print(s5)
