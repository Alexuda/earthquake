import streamlit as st
import pandas as pd

# 페이지 제목
st.title("📌 환자 위치 기반 지진 위험도 분석")

# 데이터 로드 (df_new가 정의되어 있어야 합니다)
# 예: df_new = pd.read_csv('your_data.csv') 

# 위험도 매핑 딕셔너리
risk_dict = {0: '높음', 1: '낮음', 2: '중간'}

# 1. 사이드바 또는 메인 화면에서 입력 받기
st.subheader("새로운 환자 데이터 입력")
col1, col2 = st.columns(2)

with col1:
    lat = st.number_input("위도 입력", value=36.0, format="%.4f")
with col2:
    lon = st.number_input("경도 입력", value=127.0, format="%.4f")

# 2. 분석 버튼 생성
if st.button("위험도 분석 시작"):
    # 위도, 경도 입력 주변의 지진 찾기
    near_df = df_new[
        (df_new['위도'] >= lat - 5) & (df_new['위도'] <= lat + 5) & 
        (df_new['경도'] >= lon - 5) & (df_new['경도'] <= lon + 5)
    ]

    if not near_df.empty:
        # 주변 군집의 비율 계산
        cluster_ratio = near_df['cluster'].value_counts(normalize=True)
        
        # 가장 많은 군집 찾기
        main_cluster = cluster_ratio.idxmax()
        risk_level = risk_dict[main_cluster]

        # 3. 결과 출력
        st.divider()
        st.subheader("분석 결과")
        
        # 위험도에 따른 색상 강조
        if risk_level == '높음':
            st.error(f"⚠️ 해당 지역의 위험도는 **[{risk_level}]** 입니다.")
        elif risk_level == '중간':
            st.warning(f"⚡ 해당 지역의 위험도는 **[{risk_level}]** 입니다.")
        else:
            st.success(f"✅ 해당 지역의 위험도는 **[{risk_level}]** 입니다.")
            
        # 추가 정보: 주변 데이터 개수 확인
        st.info(f"검색된 주변 지진 데이터 개수: {len(near_df)}개")
        
    else:
        st.error("입력하신 좌표 주변 5도 이내에 지진 데이터가 존재하지 않습니다.")