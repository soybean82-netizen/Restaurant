# -*- coding: utf-8 -*-
import streamlit as st
import config
import data_provider
import filter_engine
import ui_components

def main():
    # 1. Streamlit 페이지 설정 (사이드바가 필요 없으므로 기본 와이드 또는 센터드 설정)
    st.set_page_config(
        page_title="경주 맛집 추천 가이드",
        page_icon="🍴",
        layout="centered"
    )
    
    # 2. 커스텀 CSS 주입
    ui_components.inject_custom_css()
    
    # 3. 메인 레이아웃 타이틀 렌더링
    st.markdown('<div class="main-title">🍴 경주 맛집 추천 가이드</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-title">원하는 지역, 메뉴 종류, 방문 요일을 선택하여 오늘 갈 수 있는 맛집을 찾아보세요!</div>', unsafe_allow_html=True)
    
    # 4. 가로 배치 필터 폼 렌더링 (타이틀 아래, 결과 카드 상단)
    selected_location, selected_category, selected_day = ui_components.render_filter_form()
    st.write("") # 간격 조정을 위한 빈 공백 추가
    
    # 5. 데이터 로드 (config.py에 정의된 구글 시트 URL 사용)
    df, is_backup = data_provider.load_restaurant_data(config.GOOGLE_SHEET_CSV_URL)
    
    # 6. 백업 데이터 모드일 때 친절한 안내 메시지 표시
    if is_backup:
        st.info(
            "💡 현재 **데모(백업) 데이터 모드**로 작동 중입니다.\n\n"
            "추후 직접 생성하신 구글 스프레드시트 데이터를 연동하시려면, "
            "`config.py` 파일의 `GOOGLE_SHEET_CSV_URL` 변수에 구글 스프레드시트의 "
            "**'웹에 게시 (쉼표로 구분된 값 .csv)'** 주소를 입력해 주세요."
        )
        
        # 가이드 접기/펼치기 제공
        with st.expander("ℹ️ 구글 스프레드시트 연동 방법 보기"):
            st.markdown(
                """
                1. 구글 스프레드시트 작성 (헤더 컬럼명: `식당명`, `지역`, `카테고리`, `휴무일`, `대표메뉴`, `주소`, `전화번호`, `비고`)
                2. 스프레드시트 상단 메뉴에서 **[파일] ➡️ [공유] ➡️ [웹에 게시]** 클릭
                3. 링크 유형을 '전체 문서'에서 원하는 시트로 선택하거나 그대로 둔 후, 형식을 **[쉼표로 구분된 값(.csv)]**으로 선택
                4. **[게시]** 버튼 클릭 후 생성되는 URL 복사
                5. `config.py`의 `GOOGLE_SHEET_CSV_URL = "복사한 URL"`로 저장 후 앱 새로고침
                """
            )
            
    # 7. 데이터 필터링 수행
    filtered_df = filter_engine.filter_restaurants(
        df=df,
        location=selected_location,
        category=selected_category,
        day_of_week=selected_day
    )
    
    # 8. 필터링된 결과 렌더링
    ui_components.render_restaurant_list(filtered_df)

if __name__ == "__main__":
    main()
