import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# pandas는 데이터 분석을 위한 Series와 DataFrame을 준비하기 위해 사용하는 패키지(모듈)임
# Series (시리즈) : numpy의 1차원배열(벡터) 또는 리스트에 인덱스 라벨을 추가 지정한 것

# 1. Series 객체 생성
# 예) 각 도시의 2025년도 인구 데이터를 시리즈로 만든다면
s = pd.Series([12356784, 5437689, 3440451, 2805246], index=['서울', '부산', '인천', '대구'])
print(s)
'''
서울    12356784
부산     5437689
인천     3440451
대구     2805246
'''
# Series 객체 생성시 인덱스 라벨은 생략할 수 있다.
# 생략 시 자동으로 0으로 시작하는 정수가 인덱스 라벨로 표시됨
print(pd.Series(range(10)))

# 2. DataFrame (데이터프레임 : 표 - 2차원베열(행렬, metrix)) 만들기
# 변수 = pd.DataFrame(행렬 | 행렬변수 | 사전자료형변수dict, index=행인덱스라벨, column=열인덱스라벨)
data = {
    '2022': [12350000, 5437000, 3440200, 2805246],
    '2023': [12570000, 5437200, 3440300, 2806246],
    '2024': [12830000, 5437550, 3440400, 2807246],
    '2025': [13170000, 5438120, 3440500, 2808246],
    '지역': ['수도권', '경상권', '수도권', '경상권'],
    '2015-2019 증가율': [0.0283, 0.0163, 0.0982, 0.0141],
}
print(type(data)) # <class 'dict'>
print(data)

# 사전(dict)자료에  저장된 값에 대해 컬럼 나열 순서를 재배치하려 할 때 DataFrame 이용할 수 있음
# 예) 가로 한 줄로 출력되는 것을 표(table)형태로 만들고자 한다면, 컬럼 라벨(위쪽에 가로로 표시)을 준비함
columns_lbl = ['지역', '2022', '2023', '2025', '2015-2019 증가율']
# 인덱스라벨(행라벨, 왼쪽에 세로로 표시)준비함
index_lbl = ['서울', '부산', '인천', '대구']
df = pd.DataFrame(data, columns=columns_lbl, index=index_lbl)
print(df)

# DataFrame 생성시 columns 라벨을 생략하면, 사전의 데이터 구성 순서대로 프레임 구성됨
df2 = pd.DataFrame(data, index=index_lbl)
print(df2)

# DataFrame 생성시 행과 열 인덱스 모두 생략 가능
df3 = pd.DataFrame(np.arange(12).reshape(3, 4))
print(df3)

# 데이터 파일 입출력 기능 제공
# 파일에 저장(출력) : 데이터프레임.to_파일종류('파일명.확장자', 속성='값', ...)
# df.to_csv('test.csv', mode='w', sep=',')

# 데이터 파일 읽기 기능 제공
# 데이터프레임변수 = pd.read_파일종류('파일명.확장자', 속성='값', ...)
df4 = pd.read_csv('sample.csv')
print(df4)