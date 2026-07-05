# -*- coding: utf-8 -*-
import pandas as pd
import streamlit as st
import config

# 로드 실패 혹은 URL 공백 시 제공할 5가지 예시 샘플 데이터 (백업 데이터)
BACKUP_DATA = [
    {
        "식당명": "경주 한우정",
        "지역": "진현동",
        "카테고리": "육고기",
        "휴무일": "월, 화",
        "대표메뉴": "한우 갈비살",
        "주소": "경주시 진현동 123",
        "전화번호": "054-123-4567",
        "비고": "매주 월요일, 화요일 휴무"
    },
    {
        "식당명": "포구 횟집",
        "지역": "시래동",
        "카테고리": "회",
        "휴무일": "일",
        "대표메뉴": "자연산 모듬회",
        "주소": "경주시 시래동 202",
        "전화번호": "054-567-8901",
        "비고": "일요일 휴무"
    },
    {
        "식당명": "보불로 짬뽕",
        "지역": "보불로",
        "카테고리": "중식",
        "휴무일": "수",
        "대표메뉴": "차돌 짬뽕",
        "주소": "경주시 보불로 789",
        "전화번호": "054-345-6789",
        "비고": "수요일 휴무"
    },
    {
        "식당명": "동천 국수",
        "지역": "동천동",
        "카테고리": "면류",
        "휴무일": "없음",
        "대표메뉴": "잔치국수",
        "주소": "경주시 동천동 456",
        "전화번호": "054-234-5678",
        "비고": "연중무휴"
    },
    {
        "식당명": "황성 해물찜",
        "지역": "황성동",
        "카테고리": "해산물",
        "휴무일": "목요일",
        "대표메뉴": "매콤 해물찜",
        "주소": "경주시 황성동 101",
        "전화번호": "054-456-7890",
        "비고": "매주 목요일 휴무"
    }
]

@st.cache_data(show_spinner="구글 스프레드시트에서 데이터를 실시간으로 가져오는 중...")
def load_restaurant_data(url: str) -> tuple[pd.DataFrame, bool]:
    """
    구글 스프레드시트 CSV URL로부터 데이터를 읽어와 Pandas DataFrame으로 반환합니다.
    URL이 비어 있거나 읽기에 실패하면 사전에 준비된 백업 데이터를 사용하고,
    백업 데이터 사용 여부를 가리키는 플래그를 함께 반환합니다.
    
    Returns:
        tuple[pd.DataFrame, bool]: (데이터프레임, 백업데이터 사용 여부)
    """
    # 1. URL이 비어 있는 경우 백업 데이터 반환
    if not url or not url.strip():
        backup_df = pd.DataFrame(BACKUP_DATA)
        return backup_df, True
        
    try:
        # 2. Pandas를 이용해 구글 시트 CSV 데이터 실시간 로드
        # read_csv 사용 시 인코딩 문제에 대비해 utf-8을 기본으로 하되 오류 대응
        df = pd.read_csv(url.strip())
        
        # 필수 컬럼 검사 (최소한의 컬럼들이 있는지 확인)
        required_cols = ["식당명", "지역", "카테고리", "휴무일"]
        for col in required_cols:
            if col not in df.columns:
                raise ValueError(f"필수 컬럼 '{col}'이 스프레드시트에 없습니다.")
                
        # 데이터가 정상 로드된 경우
        return df, False
        
    except Exception as e:
        # 3. 로드 중 에러가 발생한 경우 에러 메시지를 기록하고 백업 데이터 반환
        st.warning(f"스프레드시트 데이터를 가져오지 못했습니다. 백업 데이터로 대체합니다. (에러: {e})")
        backup_df = pd.DataFrame(BACKUP_DATA)
        return backup_df, True
