# -*- coding: utf-8 -*-
import pandas as pd

def filter_restaurants(
    df: pd.DataFrame, 
    location: str, 
    category: str, 
    day_of_week: str
) -> pd.DataFrame:
    """
    사용자가 선택한 [지역], [메뉴 카테고리], [방문 요일]을 바탕으로 식당 목록을 필터링합니다.
    
    Args:
        df (pd.DataFrame): 식당 데이터프레임
        location (str): 선택한 지역 (예: "진현동", "전체")
        category (str): 선택한 메뉴 카테고리 (예: "육고기", "전체")
        day_of_week (str): 방문하고자 하는 요일 (예: "월요일", "화요일")
        
    Returns:
        pd.DataFrame: 필터링된 식당 목록
    """
    # 원본 데이터 보호를 위한 복사
    filtered_df = df.copy()
    
    if filtered_df.empty:
        return filtered_df

    # 1. [지역] 필터링
    # "전체"를 선택했을 경우 필터링을 건너뜁니다.
    if location and location != "전체":
        filtered_df = filtered_df[filtered_df["지역"] == location]

    # 2. [메뉴 카테고리] 필터링
    # "전체"를 선택했을 경우 필터링을 건너뜁니다.
    if category and category != "전체":
        filtered_df = filtered_df[filtered_df["카테고리"] == category]

    # 3. [방문 요일] 필터링 (해당 요일이 휴무일인 식당 제외)
    if day_of_week:
        # 요일의 첫 글자 추출 (예: '월요일' -> '월', '일요일' -> '일')
        day_char = day_of_week[0]
        
        # 휴무일 컬럼의 결측치(NaN)를 '없음' 문자열로 대체하고 문자열 타입으로 변환
        filtered_df["휴무일_temp"] = filtered_df["휴무일"].fillna("없음").astype(str)
        
        # 휴무일 컬럼에 선택한 요일의 첫 글자(예: '월')가 포함되어 있으면 해당 행 제외
        # str.contains를 사용하여 유연하게 매칭합니다.
        # 예: 휴무일이 '월,화' 또는 '매주 월요일'일 경우 '월'이 포함되어 제외됨
        filtered_df = filtered_df[~filtered_df["휴무일_temp"].str.contains(day_char)]
        
        # 임시 생성한 컬럼 삭제
        filtered_df = filtered_df.drop(columns=["휴무일_temp"])

    return filtered_df
