# -*- coding: utf-8 -*-
import streamlit as st
import datetime
import config
import pandas as pd

def inject_custom_css():
    """
    UI 디자인 개선: 명도 대비를 극대화하여 가독성을 높이고,
    모바일 반응형 레이아웃을 지원하는 커스텀 CSS를 주입합니다.
    """
    st.markdown(
        """
        <style>
        /* 메인 타이틀 스타일 */
        .main-title {
            font-size: 2.2rem;
            font-weight: 800;
            background: linear-gradient(45deg, #FF4B4B, #FF8F00);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 2px;
            text-align: center;
        }
        .sub-title {
            color: #7f8c8d;
            font-size: 1rem;
            margin-bottom: 30px;
            text-align: center;
        }
        
        /* 맛집 카드 컨테이너 스타일 (밝은 배경 채택하여 텍스트 가독성 극대화) */
        .restaurant-card {
            background-color: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 16px;
            padding: 24px;
            margin-bottom: 20px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
            transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
        }
        
        /* 카드 호버 효과 */
        .restaurant-card:hover {
            transform: translateY(-3px);
            border-color: #FF4B4B;
            box-shadow: 0 10px 20px -3px rgba(255, 75, 75, 0.1), 0 4px 6px -2px rgba(255, 75, 75, 0.05);
        }
        
        /* 식당 이름 (최상단 타이틀로 크게 표시) */
        .restaurant-name {
            font-size: 1.5rem;
            font-weight: 800;
            color: #111111; /* 선명하고 진한 검정색 */
            margin-bottom: 12px;
            display: flex;
            align-items: center;
            border-bottom: 2px solid #f7fafc;
            padding-bottom: 8px;
        }
        
        /* 뱃지 공통 스타일 */
        .badge {
            display: inline-block;
            padding: 4px 10px;
            border-radius: 9999px;
            font-size: 0.75rem;
            font-weight: 700;
            margin-right: 6px;
            margin-bottom: 8px;
        }
        .badge-location {
            background-color: #e0f2fe;
            color: #0369a1;
            border: 1px solid #bae6fd;
        }
        .badge-category {
            background-color: #fef3c7;
            color: #b45309;
            border: 1px solid #fde68a;
        }
        .badge-closed {
            background-color: #fee2e2;
            color: #b91c1c;
            border: 1px solid #fecaca;
        }
        
        /* 맛집 정보 행 스타일 */
        .restaurant-info {
            font-size: 0.95rem;
            color: #2d3748; /* 대비가 뚜렷한 다크 그레이 */
            margin: 8px 0;
            line-height: 1.5;
        }
        
        .info-label {
            font-weight: 700;
            color: #4a5568; /* 라벨용 어두운 그레이 */
            width: 80px;
            display: inline-block;
        }
        
        .signature-menu {
            color: #dc2626; /* 노란색 대신 밝은 배경에서 잘 보이는 진한 다홍/빨강색 채택 */
            font-weight: 700;
        }
        
        /* 모바일 최적화를 위한 미디어 쿼리 (가변 폰트 및 여백 조정) */
        @media (max-width: 640px) {
            .restaurant-card {
                padding: 16px !important;
                margin-bottom: 15px !important;
            }
            .restaurant-name {
                font-size: 1.25rem !important;
                margin-bottom: 8px !important;
                padding-bottom: 6px !important;
            }
            .restaurant-info {
                font-size: 0.85rem !important;
                margin: 6px 0 !important;
            }
            .info-label {
                width: 70px !important;
            }
            .badge {
                font-size: 0.7rem !important;
                padding: 2px 8px !important;
                margin-right: 4px !important;
                margin-bottom: 6px !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True
    )

def render_filter_form() -> tuple[str, str, str]:
    """
    사이드바 형식을 제거하고 화면 상단에 st.columns(3)를 활용하여 
    [지역 선택], [카테고리 선택], [방문 요일 선택] 필터 폼을 가로로 정렬해 배치합니다.
    요일은 오늘 요일이 기본값으로 자동 설정됩니다.
    
    Returns:
        tuple[str, str, str]: (선택한 지역, 선택한 카테고리, 선택한 요일)
    """
    # 3열 가로 정렬 레이아웃 생성
    col1, col2, col3 = st.columns(3)
    
    # 1. 지역 선택 (선택지에 '전체' 추가)
    location_options = ["전체"] + config.LOCATIONS
    with col1:
        selected_location = st.selectbox(
            "📍 지역 선택", 
            options=location_options,
            index=0,
            help="식당이 위치한 동네를 선택해 주세요."
        )
    
    # 2. 메뉴 카테고리 선택 (선택지에 '전체' 추가)
    category_options = ["전체"] + config.CATEGORIES
    with col2:
        selected_category = st.selectbox(
            "🏷️ 카테고리 선택",
            options=category_options,
            index=0,
            help="원하는 음식 종류를 선택해 주세요."
        )
    
    # 3. 방문 요일 선택 (기본값을 오늘 요일로 설정)
    today_idx = datetime.datetime.today().weekday()  # 0: 월요일, ..., 6: 일요일
    with col3:
        selected_day = st.selectbox(
            "📅 방문 요일 선택",
            options=config.DAYS_OF_WEEK,
            index=today_idx,
            help="휴무일을 제외하고 영업하는 식당만 필터링합니다."
        )
        
    return selected_location, selected_category, selected_day

def render_restaurant_list(df: pd.DataFrame):
    """
    필터링된 식당 목록을 가독성과 모바일 환경을 배려한 카드 형태로 출력합니다.
    식당명이 카드 최상단에 명확하게 노출되도록 렌더링 버그를 해결했습니다.
    
    Args:
        df (pd.DataFrame): 필터링된 식당 데이터
    """
    if df.empty:
        st.info("💡 선택하신 조건에 맞는 식당이 없습니다. 다른 조건으로 검색해 보세요!")
        return
        
    st.markdown(f"**총 {len(df)}개**의 맛집이 검색되었습니다.")
    st.write("---")
    
    for _, row in df.iterrows():
        # 데이터프레임에서 정확한 키를 바탕으로 필드 추출
        name = row.get("식당명", "이름 없음")
        loc = row.get("지역", "정보 없음")
        cat = row.get("카테고리", "정보 없음")
        closed = row.get("휴무일", "없음")
        menu = row.get("대표메뉴", "정보 없음")
        address = row.get("주소", "정보 없음")
        phone = row.get("전화번호", "정보 없음")
        memo = row.get("비고", "")
        
        # 비고란 유효성 검사 후 HTML 추가 구성
        memo_html = f'<div class="restaurant-info"><span class="info-label">💡 설명:</span> {memo}</div>' if pd.notna(memo) and str(memo).strip() != "" else ""
        
        # 카드 HTML 템플릿 생성 (식당명이 최상단에 큰 타이틀로 명확히 표시됨)
        card_html = f"""
        <div class="restaurant-card">
            <div class="restaurant-name">🍴 {name}</div>
            <div>
                <span class="badge badge-location">📍 {loc}</span>
                <span class="badge badge-category">🏷️ {cat}</span>
                <span class="badge badge-closed">❌ 휴무: {closed}</span>
            </div>
            <div class="restaurant-info" style="margin-top: 14px;">
                <span class="info-label">⭐ 대표메뉴:</span> <span class="signature-menu">{menu}</span>
            </div>
            <div class="restaurant-info">
                <span class="info-label">🏠 주소:</span> {address}
            </div>
            <div class="restaurant-info">
                <span class="info-label">📞 전화:</span> {phone}
            </div>
            {memo_html}
        </div>
        """
        st.markdown(card_html, unsafe_allow_html=True)
