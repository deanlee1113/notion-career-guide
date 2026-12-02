#!/usr/bin/env python3
"""수강생용 따라 하기 가이드(index.html)를 만든다. 실행: python3 build.py"""
import html, os, json

HERE = os.path.dirname(os.path.abspath(__file__))

# (글, 사진 이름 또는 None, 주의 문구 또는 None)
S = [
 dict(id="d1-1", day=1, no=1, title="노션 시작하기", goal="내 취업 준비 페이지를 하나 만듭니다.",
  steps=[
   ("notion.com 에 들어가 가입합니다. 이메일이나 구글 계정으로 가입할 수 있고, 이미 가입했으면 로그인합니다.", None, "가입할 때 용도를 물으면 개인용을 고릅니다. 개인용은 무료입니다. 무료 요금제는 혼자 쓸 때 블록을 5,000개까지 만들 수 있습니다. 이 수업에서 만드는 양은 그보다 훨씬 적습니다."),
   ("노션 화면은 두 부분입니다. 왼쪽은 페이지 목록(사이드바), 오른쪽은 글을 쓰는 곳", "d1-1_01_화면구조", None),
   ("사이드바 맨 아래의 워크스페이스 이름을 누르고 '설정'을 누릅니다. 왼쪽 목록에서 워크스페이스 아래의 '일반'을 누르고, 워크스페이스 이름을 '○○의 취업 준비'처럼 알아보기 쉽게 바꿉니다.", None, None),
   ("사이드바에서 '새 페이지'를 누릅니다.", "d1-1_02_새페이지_버튼", None),
   ("빈 페이지가 열립니다. 커서는 제목 자리에 있습니다.", "d1-1_03_빈페이지", "화면 아래쪽 '시작하기' 버튼들(받아쓰기, AI, 데이터베이스 등)은 누르지 않습니다."),
   ("제목을 입력합니다. 예: 김부산의 취업 준비", "d1-1_04_제목입력", None),
   ("제목 위에 마우스를 올리면 '아이콘 추가'가 나타납니다. 누르면 아이콘 하나가 바로 들어가고, 고르는 창이 함께 열립니다.", "d1-1_05_아이콘추가_버튼", "마우스를 올려야만 보입니다. 안 보이면 제목 바로 위로 마우스를 옮깁니다."),
   ("처음 들어간 아이콘은 임의로 고른 것입니다. 창에서 원하는 이모지를 눌러 바꿉니다. 검색 칸에 단어를 입력해 찾을 수도 있습니다.", "d1-1_06_아이콘_선택창", None),
   ("아이콘이 붙으면 사이드바 목록에도 같은 아이콘이 보입니다.", "d1-1_07_아이콘_적용", None),
  ],
  check=["가입과 로그인 완료", "워크스페이스 이름 바꾸기 완료", "새 페이지 만들기 완료", "제목 입력 완료", "아이콘 넣기 완료"]),

 dict(id="d1-2", day=1, no=2, title="페이지와 블록", goal="블록 다섯 가지로 취업 준비 기본 페이지를 채웁니다.",
  steps=[
   ("제목 끝을 누르고 엔터를 누르면 제목 아래에 빈 줄이 생깁니다. 빈 줄에서 / 를 입력하면 블록 메뉴가 열립니다. 노션의 모든 내용은 이 '블록'으로 만듭니다.", "d1-2_01_슬래시_메뉴", None),
   ("/ 뒤에 '제목2'를 입력하고 엔터를 누릅니다. 그다음 '이번 주 할 일'을 입력합니다.", "d1-2_02_제목2_검색", "'제목2'와 '제목2 · 전환'처럼 같은 이름이 두 개 보이면 위쪽을 고릅니다. 할 일 목록, 콜아웃, 토글도 같습니다."),
   ("다음 줄에서 /할 까지 입력하고 '할 일 목록'을 고릅니다.", "d1-2_03_할일목록_검색", "'/할 일'처럼 띄어 쓰면 메뉴가 닫히고 글자가 그대로 입력됩니다. '/할'까지만 입력하고 목록에서 고릅니다."),
   ("할 일을 세 개 입력합니다. 엔터를 누르면 다음 체크박스가 생기고, 빈 줄에서 엔터를 한 번 더 누르면 목록이 끝납니다.", "d1-2_04_할일목록_완성", None),
   ("/콜아웃 을 고릅니다. 눈에 띄어야 하는 내용을 넣는 상자입니다.", "d1-2_05_콜아웃_검색", None),
   ("콜아웃 안에 취업 목표를 입력합니다.", "d1-2_06_콜아웃_입력", "콜아웃에서 빠져나오려면 상자 아래 빈 곳을 누릅니다."),
   ("/토글 을 입력하고 '토글 목록'을 고릅니다. 제목은 '준비 서류 체크'로 합니다.", "d1-2_07_토글_검색", None),
   ("왼쪽 ▶ 를 눌러 토글을 펼칩니다.", "d1-2_08_토글_펼치기", "닫힌 상태에서 엔터를 누르면 안쪽이 아니라 토글이 하나 더 생깁니다. 반드시 먼저 펼칩니다."),
   ("펼쳐진 안쪽을 눌러 내용을 입력합니다.", "d1-2_09_토글_내용입력", None),
   ("토글 아래 빈 곳을 눌러 토글 밖으로 나옵니다. 사진을 넣습니다. 빈 줄에 /이미지 를 입력하고 '이미지'를 고릅니다.", "d1-2_12_이미지_검색", None),
   ("'업로드'로 내 컴퓨터의 사진을 올립니다. 올릴 사진이 없으면 'Unsplash'에서 무료 사진을 검색해 고릅니다.", "d1-2_13_이미지_창", None),
   ("사진이 들어옵니다. 사진 가장자리를 끌면 크기가 바뀝니다.", "d1-2_14_이미지_완성", None),
   ("파일도 같은 방법입니다. /파일 을 고르면 이력서 PDF 같은 파일을 올릴 수 있습니다.", "d1-2_15_파일_검색", "무료 요금제는 파일 하나에 5MB까지 올릴 수 있습니다."),
   ("인터넷 주소를 복사해 빈 줄에 붙여 넣으면 '붙여넣기 형식'을 묻습니다. 'URL'을 고르면 글자 링크로 들어갑니다. 카드 모양인 '북마크'는 3교시에 합니다.", "d1-2_16_주소_붙여넣기", None),
   ("빈 줄에 /페이지 를 입력하고 '페이지'를 고릅니다. 하위 페이지가 만들어지고 바로 그 페이지가 열립니다. 제목을 '자기소개·목표 관리'로 입력합니다.", "d1-2_10_하위페이지_검색", "'페이지 링크'가 아니라 맨 위의 '페이지'를 고릅니다."),
   ("왼쪽 위 경로에서 원래 페이지 이름을 누르면 돌아갑니다. 방금 만든 하위 페이지가 링크로 보입니다.", "d1-2_11_하위페이지_링크", None),
  ],
  check=["제목2 넣기 완료", "할 일 목록 3개 만들기 완료", "콜아웃에 목표 입력 완료", "토글 안에 내용 넣기 완료", "이미지와 파일 넣기 완료", "하위 페이지 만들기 완료"]),

 dict(id="d1-3", day=1, no=3, title="나만의 노션 페이지 만들기", goal="자기소개·목표 관리 페이지를 꾸밉니다.",
  steps=[
   ("2교시에 만든 '자기소개·목표 관리' 링크를 눌러 하위 페이지로 들어갑니다. 제목 끝을 누르고 엔터를 눌러 빈 줄을 만듭니다.", "d1-3_01_하위페이지_제목", None),
   ("이번에는 / 메뉴를 열지 않고 기호로 만듭니다. 빈 줄에 ## 를 입력합니다.", "d1-3_02_마크다운_샵입력", None),
   ("스페이스를 누르는 순간 제목2로 바뀝니다. '나는 이런 사람'을 입력합니다.", "d1-3_03_마크다운_제목변환", None),
   ("같은 방법으로 - 와 스페이스는 글머리 기호, [] 와 스페이스는 체크박스가 됩니다.", "d1-3_04_마크다운_완성", None),
   ("단축키도 써 봅니다. 글자를 끌어서 고르고 Ctrl + B 를 누르면 굵어집니다. 맥은 ⌘ + B 입니다.", None, None),
   ("줄 하나에 커서를 두고 Ctrl + D 를 누르면 그 줄이 복제됩니다. 잘못했으면 Ctrl + Z 로 되돌립니다.", None, None),
   ("/열 을 입력하고 '2개의 열'을 고릅니다. 화면이 좌우로 나뉩니다.", "d1-3_05_다단_검색", None),
   ("왼쪽 칸에 '강점'을 입력합니다. 같은 줄의 오른쪽 절반을 눌러 오른쪽 칸으로 옮겨 가서 '보완할 점'을 입력합니다.", "d1-3_06_다단_완성", "칸의 경계선은 보이지 않습니다. 화면 가운데보다 오른쪽을 누르면 오른쪽 칸입니다."),
   ("열 아래 빈 곳을 눌러 열 밖으로 나옵니다. 빈 줄에 --- 를 입력하면 구분선이 생깁니다.", "d1-3_09_구분선", "열 안에서는 엔터를 눌러도 열 밖으로 나오지 않습니다. 열 아래 빈 곳을 누릅니다."),
   ("## 와 스페이스로 '자주 보는 링크' 제목을 만듭니다.", None, None),
   ("다음 줄에 /북마크 를 입력하고 '웹 북마크'를 고릅니다.", "d1-3_10_북마크_검색", None),
   ("주소 입력 칸이 나옵니다. 자주 보는 채용 사이트나 내 포트폴리오 주소를 붙여 넣고 엔터를 누릅니다.", "d1-3_11_북마크_주소", None),
   ("주소가 카드 모양으로 바뀝니다. 카드를 누르면 그 사이트가 열립니다.", "d1-3_12_북마크_완성", None),
   ("맨 위로 올라가 제목 끝을 누르고 엔터를 누릅니다. 제목 아래에 빈 줄이 생기면 /목차 를 입력하고 '목차'를 고릅니다.", "d1-3_13_목차_검색", None),
   ("페이지의 제목들이 자동으로 모입니다. 누르면 그 위치로 이동합니다.", "d1-3_14_목차_완성", "목차에는 제목1·2·3 블록만 나옵니다. 굵은 글씨로 쓴 줄은 나오지 않습니다."),
   ("제목 위에 마우스를 올려 '커버 추가'를 누릅니다. 그림이 자동으로 들어갑니다. 그림 위에 마우스를 올리면 오른쪽에 '변경하기'가 나타나고, 눌러서 다른 그림으로 바꿀 수 있습니다.", "d1-3_07_커버_추가", None),
   ("아이콘까지 넣으면 완성입니다.", "d1-3_08_아이콘_커버_완성", None),
  ],
  table=dict(title="자주 쓰는 빠른 입력과 단축키", head=["입력", "결과"], rows=[
   ["# 스페이스", "제목1"], ["## 스페이스", "제목2"], ["### 스페이스", "제목3"], ["- 스페이스", "글머리 기호 목록"],
   ["1. 스페이스", "번호 매기기 목록"], ["[] 스페이스", "할 일 목록"], ["> 스페이스", "토글 목록"], ["---", "구분선"], ["Ctrl + B", "굵게"], ["Ctrl + Z", "되돌리기"], ["Ctrl + D", "블록 복제"], ["Tab", "들여쓰기"], ["Shift + Tab", "내어쓰기"], ["Ctrl + P", "페이지 검색"], ["맥에서는", "Ctrl 대신 ⌘"]]),
  check=["## 로 제목 만들기 완료", "글머리 기호와 체크박스 넣기 완료", "단축키로 굵게·복제·되돌리기 완료", "2개의 열로 나누기 완료", "구분선과 웹 북마크 넣기 완료", "목차 넣기 완료", "커버와 아이콘 넣기 완료"]),

 dict(id="d1-4", day=1, no=4, title="데이터베이스 기초", goal="'입사 지원 현황' 데이터베이스의 틀을 만듭니다.",
  intro="일반 표는 글자를 칸에 넣는 것으로 끝납니다. 데이터베이스는 줄 하나하나가 페이지이고, 칸마다 유형(날짜, 선택, 상태)이 있어서 걸러 보고 정렬하고 달력으로도 볼 수 있습니다.",
  steps=[
   ("1교시에 만든 내 페이지(예: 김부산의 취업 준비)를 엽니다. 맨 아래 빈 줄에서 /표 를 입력하고 '표 보기'를 고릅니다.", "d1-4_01_표보기_검색", "맨 위의 '표'는 단순한 표입니다. '표 보기 · 데이터베이스'라고 쓰인 것을 고릅니다."),
   ("오른쪽에 '새 데이터베이스' 창이 열립니다. '비어 있는 새 데이터 소스'를 누릅니다.", "d1-4_02b_새데이터베이스_창", "맨 위 입력 칸과 아래 추천 목록은 쓰지 않습니다. '기존 데이터 소스 연결하기'도 누르지 않습니다."),
   ("빈 표가 생깁니다.", "d1-4_02_새데이터베이스", None),
   ("'새 데이터베이스' 글자를 눌러 이름을 '입사 지원 현황'으로 입력합니다.", "d1-4_03_데이터베이스_이름", None),
   ("'속성 추가'를 누르면 유형 목록이 나옵니다. 속성은 표의 열입니다.", "d1-4_04_속성추가_유형목록", "맨 위 'AI 자동 채우기'는 쓰지 않습니다. 아래 '유형 선택'에서 고릅니다."),
   ("이름 칸에 '지원 직무'를 입력하고 유형은 '텍스트'를 고릅니다.", "d1-4_05_속성_텍스트", None),
   ("열 오른쪽 + 를 눌러 '산업'을 입력하고 '선택'을 고릅니다. 정해진 보기 중 하나를 고르는 유형", "d1-4_06_속성_선택", None),
   ("'진행 상태'를 입력하고 '상태'를 고릅니다. 할 일, 진행 중, 완료 세 묶음으로 단계를 관리합니다.", "d1-4_07_속성_상태", None),
   ("'마감일'을 입력하고 '날짜'를 고릅니다.", "d1-4_08_속성_날짜", None),
   ("첫 열의 '이름'을 누르면 메뉴가 열립니다. 맨 위 칸에서 '기업명'으로 바꿉니다.", "d1-4_09_열이름_메뉴", None),
   ("기업명, 지원 직무, 산업, 진행 상태, 마감일 다섯 열이 준비되었습니다.", "d1-4_10_속성_완성", "표가 화면보다 넓으면 좌우로 밀립니다. 오른쪽 위 ··· 메뉴의 '테마와 레이아웃'에서 페이지 너비를 넓힐 수 있습니다."),
  ],
  check=["'표 보기'로 데이터베이스 만들기 완료", "이름을 '입사 지원 현황'으로 정하기 완료", "속성 네 개 추가 완료", "첫 열을 '기업명'으로 바꾸기 완료"]),

 dict(id="d1-5", day=1, no=5, title="취업 지원 관리 시스템", goal="지원할 기업을 입력하고 보드와 캘린더로 봅니다.",
  steps=[
   ("표 아래 '+ 새 페이지'를 눌러 기업명을 입력합니다.", "d1-5_01_첫행_기업명", None),
   ("지원 직무 칸을 눌러 입력합니다.", "d1-5_02_텍스트_입력", None),
   ("산업 칸을 눌러 'IT'를 입력하면 아래에 '생성'이 나옵니다. 엔터를 누르면 보기가 새로 만들어집니다.", "d1-5_03_선택_옵션만들기", None),
   ("진행 상태 칸을 누르면 기본 단계(시작 전, 진행 중, 완료)가 나옵니다. 취업 단계로 바꾸기 위해 맨 아래 '속성 편집'을 누릅니다.", "d1-5_04a_상태_기본값", None),
   ("속성 편집 창이 열립니다. 할 일, 진행 중, 완료 세 묶음 아래에 단계가 하나씩 있습니다.", "d1-5_04b_속성편집_창", None),
   ("'시작 전'을 누르고 이름을 '관심 기업'으로 바꾼 뒤 엔터를 누릅니다. 같은 방법으로 '진행 중'은 '서류 준비'로, '완료'는 '합격'으로 바꿉니다.", "d1-5_04c_옵션_이름바꾸기", None),
   ("단계를 더합니다. '진행 중' 묶음 오른쪽의 + 를 누르고 '지원 완료'를 입력해 엔터, 이어서 '면접'을 입력해 엔터를 누릅니다.", "d1-5_04d_옵션_추가", "입력 칸은 엔터를 눌러도 닫히지 않습니다. 계속 입력하면 같은 묶음에 들어갑니다."),
   ("Esc를 눌러 입력 칸을 닫습니다. '완료' 묶음 오른쪽의 + 를 눌러 '불합격'을 더합니다. 여섯 단계가 되면 오른쪽 위 X 를 눌러 닫습니다.", "d1-5_04e_옵션_완성", "다른 묶음에 잘못 들어갔으면 그 단계를 누르고 '그룹화'에서 묶음을 바꿉니다."),
   ("이제 진행 상태 칸을 누르면 취업 단계가 나옵니다. 하나를 고릅니다.", "d1-5_07_상태_선택창", None),
   ("마감일 칸을 누르면 달력이 열립니다. 날짜를 고릅니다.", "d1-5_08_날짜_선택창", None),
   ("첫 줄이 완성되었습니다.", "d1-5_09_첫행_완성", None),
   ("같은 방법으로 관심 있는 기업을 5곳 이상 입력합니다.", "d1-5_06_표_전체", None),
   ("보기를 하나 더 만듭니다. 표 제목 '입사 지원 현황'에 마우스를 올리면 제목 바로 오른쪽에 + 가 나타납니다. 누릅니다.", "d1-5_16_보기추가_버튼", "마우스를 올려야만 보입니다. 제목 왼쪽의 + 는 블록을 추가하는 것이니 제목 오른쪽의 + 를 누릅니다."),
   ("'새 보기 추가'가 열립니다. '보드'를 고릅니다.", "d1-5_17_보기추가_종류", None),
   ("보드 보기가 생기고, 제목 아래에 '표'와 '보드'가 나란히 보입니다. 이름을 누르면 보기가 바뀝니다.", "d1-5_18_보기추가_결과", None),
   ("보드에서는 진행 상태별로 카드가 나뉩니다. 카드를 끌어 옮기면 상태가 바뀝니다.", "d1-5_13_보드_보기", None),
   ("두 번째부터는 '표', '보드'가 있는 줄에 마우스를 올리면 그 줄 오른쪽에 + 가 나타납니다. 눌러서 '캘린더'를 추가합니다.", "d1-5_18b_두번째_보기추가", None),
   ("캘린더에는 마감일 기준으로 기업이 표시됩니다.", "d1-5_14_캘린더_보기", None),
   ("오른쪽 위 화살표로 다음 달로 넘깁니다.", "d1-5_15_캘린더_12월", None),
   ("보기 세 개가 나란히 보입니다. 이름을 누르면 같은 자료를 다른 모양으로 봅니다.", "d1-5_12_보기_탭", None),
   ("보기 이름을 마우스 오른쪽 버튼으로 누르면 이름을 바꾸거나 지울 수 있습니다. 보드는 '진행 단계 보드', 캘린더는 '채용 일정 캘린더'로 바꿉니다.", "d1-5_19_보기_메뉴", None),
   ("참고로 설정 아이콘의 '레이아웃'은 보기를 추가하지 않고 지금 보기의 모양을 바꿉니다.", "d1-5_11_레이아웃_종류", "레이아웃을 여러 번 바꾸면 표가 없어지고 묶음만 남아 낯설게 보입니다. 레이아웃에서 '표'를 고른 뒤, 왼쪽 위 ← 로 한 단계 나가 '그룹화'를 누르고 '없음'으로 바꾸면 원래대로 돌아옵니다."),
  ],
  check=["기업 5곳 이상 입력 완료", "진행 상태를 취업 단계로 바꾸기 완료", "보드 보기 추가 완료", "캘린더 보기 추가 완료", "보기 이름 바꾸기 완료"]),

 dict(id="d2-1", day=2, no=1, title="데이터베이스 응용", goal="필터, 정렬, 그룹으로 진행 단계별 지원 현황을 정리합니다.",
  steps=[
   ("표 보기에서 오른쪽 위 필터 아이콘을 누릅니다. 무엇을 기준으로 거를지 고릅니다.", "d2-1_01_필터_속성고르기", None),
   ("'진행 상태'를 고르면 단계 목록이 나옵니다.", "d2-1_02_필터_값고르기", None),
   ("'진행 중' 묶음을 체크합니다. 서류 준비, 지원 완료, 면접이 한 번에 선택됩니다.", "d2-1_03_필터_진행중_선택", None),
   ("진행 중인 기업만 남습니다. 지워진 것이 아니라 잠시 가려진 것입니다.", "d2-1_04_필터_결과", "필터를 건 채 새 줄을 추가하면 그 조건이 자동으로 들어갑니다."),
   ("정렬 아이콘을 눌러 '마감일'을 고릅니다.", "d2-1_05_정렬_속성고르기", None),
   ("표 위에 '마감일' 정렬 표시가 생깁니다. 누르면 순서가 '오래된 항목 → 새로운 항목'으로 되어 있습니다. 마감이 가까운 기업이 위로 옵니다.", "d2-1_06_정렬_오름차순", None),
   ("표 위에 지금 걸린 정렬과 필터가 표시됩니다.", "d2-1_07_필터정렬_결과", None),
   ("설정 아이콘에서 '그룹화'를 누르고 '진행 상태'를 고릅니다.", "d2-1_08_그룹화_속성고르기", None),
   ("그룹 설정 화면입니다.", "d2-1_09_그룹화_설정", None),
   ("진행 단계별로 표가 나뉩니다.", "d2-1_10_그룹화_결과", None),
  ],
  check=["진행 중인 기업만 걸러 보기 완료", "마감일 순으로 정렬 완료", "진행 상태로 그룹 나누기 완료"]),

 dict(id="d2-2", day=2, no=2, title="데이터베이스 연결", goal="'준비 업무' 표를 만들어 지원 기업과 연결합니다.",
  intro="기업마다 준비할 일이 여러 개입니다. 할 일을 따로 표로 만들고 기업과 연결하면, 기업을 열었을 때 그 기업의 할 일이 함께 보입니다. 이것을 관계형이라고 합니다.",
  steps=[
   ("1일차 1교시에 만든 내 페이지(예: 김부산의 취업 준비)를 엽니다. 입사 지원 현황 표 아래 빈 줄에서 /표 를 입력하고 '표 보기'를 고른 뒤 '비어 있는 새 데이터 소스'를 누릅니다. 입사 지원 현황을 만들 때와 같은 방법입니다.", None, "페이지를 새로 만들지 않습니다. 같은 페이지 안에 표가 하나 더 생깁니다."),
   ("이름은 '준비 업무'로 입력합니다. 속성은 기한(날짜), 완료(체크박스), 유형(선택)을 추가하고, 첫 열 '이름'은 '할 일'로 바꿉니다. 할 일을 세 개 입력합니다. 한 페이지에 표 두 개가 위아래로 보입니다.", "d2-2_01_준비업무_표", None),
   ("열 오른쪽 + 를 눌러 이름에 '지원 기업'을 입력하고 유형은 '관계형'을 고릅니다.", "d2-2_02_관계형_유형고르기", None),
   ("'관계형 대상' 창이 열립니다. '입사 지원 현황'을 고릅니다.", "d2-2_03_관계형_표고르기", "이름 아래에 그 표가 들어 있는 페이지 이름이 작게 쓰여 있습니다. 내 페이지 이름이 쓰인 것을 고릅니다. '준비 업무'를 고르지 않도록 주의합니다."),
   ("'새 관계형' 창이 나옵니다. 아래쪽에 '양방향 관계형' 스위치가 꺼져 있습니다.", "d2-2_04_관계형_양방향설정", None),
   ("'양방향 관계형'을 켭니다. 아래에 반대쪽 표에 생길 열 이름(준비 업무)이 나타납니다. 그대로 둡니다.", "d2-2_05_관계형_양방향_켜기", "켜지 않으면 입사 지원 현황 쪽에는 열이 생기지 않아, 기업을 열어도 할 일이 보이지 않습니다."),
   ("'관계형 추가'를 누르면 '지원 기업' 열이 생깁니다.", "d2-2_06_관계형_열_추가됨", None),
   ("지원 기업 칸을 누르면 기업 목록이 나옵니다. 이 할 일이 속한 기업을 고릅니다.", "d2-2_07_연결할_기업_고르기", None),
   ("기업이 연결되었습니다.", "d2-2_08_기업_연결됨", None),
   ("나머지 할 일도 같은 방법으로 기업과 연결합니다. 할 일 하나에 기업을 두 곳 이상 연결할 수도 있습니다.", None, None),
   ("위쪽 입사 지원 현황 표를 오른쪽 끝까지 밀어 봅니다. '준비 업무' 열이 생겼고 기업별 할 일이 보입니다.", "d2-2_10_지원현황_준비업무열", None),
  ],
  check=["'준비 업무' 데이터베이스 만들기 완료", "관계형 속성 '지원 기업' 추가 완료", "양방향 켜기 완료", "할 일을 기업과 연결 완료"]),

 dict(id="d2-3", day=2, no=3, title="나만의 노션 템플릿 제작", goal="기업 분석·면접 준비 양식을 한 번 만들어 계속 씁니다.",
  steps=[
   ("입사 지원 현황에서 파란 '새로 만들기' 옆 화살표를 누르고 '새 템플릿'을 고릅니다.", "d2-3_01_새로만들기_메뉴", None),
   ("템플릿 편집 화면이 열립니다. 위에 노란 띠가 보이면 템플릿을 고치는 중입니다.", "d2-3_02_템플릿_편집창", None),
   ("제목 칸('새 페이지'라고 흐리게 쓰인 곳)에 '기업 분석·면접 준비'를 입력합니다. 이것이 템플릿의 이름이 됩니다.", None, None),
   ("속성들 아래 본문의 빈 곳을 누릅니다. ## 와 스페이스로 '기업 분석' 제목을 만들고, 그 아래에 - 와 스페이스로 '주요 사업과 제품', '최근 뉴스 3가지', '경쟁사와 차별점' 세 줄을 입력합니다.", None, "속성 칸(마감일, 산업 등)은 비워 둡니다. 기업마다 다르게 채울 값이기 때문입니다."),
   ("같은 방법으로 '지원 동기' 제목을 만들고 그 아래에 '내가 이 회사에 맞는 이유' 한 줄을 입력합니다.", None, None),
   ("'면접 예상 질문' 제목을 만들고, 그 아래에 [] 와 스페이스로 체크박스 네 줄을 입력합니다: '자기소개 1분', '지원 동기', '직무 관련 경험', '마지막으로 하고 싶은 말'. 완성하면 이런 모습입니다.", "d2-3_03_템플릿_본문완성", "글머리 기호 목록에서 빠져나오려면 빈 줄에서 엔터를 한 번 더 누릅니다."),
   ("바깥을 눌러 닫고 화살표를 다시 누르면 방금 만든 템플릿이 목록에 있습니다.", "d2-3_04_템플릿_목록", None),
   ("기업 이름에 마우스를 올리면 오른쪽에 '열기'가 나타납니다. 누릅니다.", "d2-3_05_기업페이지_열기", "기업 이름 글자를 누르면 페이지가 열리지 않고 이름을 고치는 상태가 됩니다. '열기'를 누릅니다."),
   ("기업 페이지가 오른쪽에 열립니다. 본문이 비어 있으면 아래에 템플릿 이름이 보입니다.", "d2-3_05b_빈페이지_템플릿이름", None),
   ("템플릿 이름을 누르면 양식이 한 번에 들어옵니다.", "d2-3_06_템플릿_적용됨", None),
   ("템플릿에 제출 서류 체크를 더합니다. '새로 만들기' 옆 화살표를 누르고, 템플릿 이름 오른쪽 ··· 에서 '편집'을 고릅니다. 맨 아래에 '제출 서류 체크' 제목과 할 일 다섯 개를 입력합니다.", "d2-3_12_서류체크_추가", "이미 양식을 넣은 페이지에는 반영되지 않습니다. 고친 뒤에 새로 만드는 페이지부터 들어갑니다."),
   ("템플릿을 매번 고르지 않도록 기본으로 정합니다. '새로 만들기' 옆 화살표를 누르고, 템플릿 이름 오른쪽 ··· 를 눌러 '기본으로 설정'을 고릅니다.", "d2-3_07_템플릿_메뉴", None),
   ("어디에 적용할지 묻습니다. '입사 지원 현황의 모든 보기에 적용'을 누릅니다.", "d2-3_08_기본설정_범위", None),
   ("템플릿 이름 옆에 '기본' 표시가 붙습니다.", "d2-3_09_기본_표시", None),
   ("파란 '새로 만들기'를 누릅니다. 양식이 이미 들어 있는 페이지가 열립니다. 제목에 들어온 템플릿 이름을 지우고 기업명을 입력합니다.", "d2-3_11_제목_기업명", "제목에 템플릿 이름이 그대로 들어옵니다. 지우지 않으면 새 기업의 이름이 모두 같아집니다."),
   ("양식을 실제로 채웁니다. 관심 기업 한 곳을 정해 기업 분석 세 줄과 지원 동기 한 줄을 입력합니다.", None, None),
  ],
  check=["새 템플릿 만들기 완료", "기업 분석·면접 준비 항목 넣기 완료", "기업 페이지에 템플릿 적용 완료", "제출 서류 체크 추가 완료", "기본 템플릿으로 설정 완료", "새 기업 페이지에 내용 채우기 완료"]),

 dict(id="d2-4", day=2, no=4, title="통합 대시보드 구성", goal="My Career Dashboard의 기본 구조를 완성합니다.",
  intro="대시보드는 새 자료를 만드는 것이 아닙니다. 이미 만든 데이터베이스를 원하는 모양으로 한 화면에 불러오는 것입니다.",
  steps=[
   ("사이드바에서 '새 페이지'를 눌러 'My Career Dashboard'라는 페이지를 새로 만듭니다. 대시보드는 이 페이지에 만듭니다.", None, None),
   ("제목을 입력하고 엔터를 누르면 빈 줄이 생깁니다. 빈 줄에서 /연결 을 입력하고 '데이터 소스 보기 연결'을 고릅니다.", "d2-4_01_보기연결_검색", "/데이터베이스 로 찾으면 목록 맨 아래에 있어 찾기 어렵습니다. /연결 로 찾습니다."),
   ("오른쪽에 창이 열립니다. 아래 '기존 데이터 소스'에서 '준비 업무'를 고릅니다.", "d2-4_02_연결할_표_고르기", "'비어 있는 새 데이터 소스'를 누르면 새 표가 만들어집니다. 이름 아래에 내 페이지 이름이 쓰인 것을 고릅니다."),
   ("어떤 보기로 불러올지 고릅니다. '새 표 보기'를 누릅니다.", "d2-4_03_보기_선택", None),
   ("준비 업무가 대시보드에 들어왔습니다. 이름 앞 화살표는 원본이 다른 곳에 있다는 표시입니다. 여기서 고치면 원본도 같이 바뀝니다.", "d2-4_04_연결된_보기_완성", None),
   ("이번에는 입사 지원 현황을 불러옵니다. 준비 업무 표 아래 빈 곳을 눌러 빈 줄을 만들고, 다시 /연결 을 입력해 '데이터 소스 보기 연결'을 고른 뒤 '입사 지원 현황'을 누릅니다.", "d2-4_05_지원현황_고르기", None),
   ("보기 목록에 1일차에 만든 보기들이 나옵니다. 보드 보기를 고릅니다. 보기 이름은 각자 다를 수 있습니다.", "d2-4_06_보드_고르기", None),
   ("지원 현황 보드가 들어옵니다. 여기서 카드를 옮겨도 원본의 진행 상태가 바뀝니다.", "d2-4_07_보드_완성", None),
   ("위로 올라가 준비 업무에 필터를 겁니다. '준비 업무' 제목 줄 오른쪽의 필터 아이콘(줄 세 개)을 누르고 '완료'를 고릅니다.", "d2-4_08_필터_완료고르기", "아이콘은 그 줄에 마우스를 올려야 보입니다."),
   ("'체크 표시되지 않음'을 고릅니다.", "d2-4_09_필터_체크안됨", None),
   ("아직 끝내지 않은 할 일만 남습니다. 이 필터는 대시보드에만 걸리고 원본 표는 그대로입니다.", "d2-4_10_필터_결과", None),
   ("할 일 하나를 골라 완료 칸을 체크합니다. 목록에서 바로 사라집니다. 원본 표가 있는 내 페이지로 가 보면 그 할 일에 체크가 되어 있습니다.", None, None),
   ("이제 페이지를 정돈합니다. 제목 맨 끝을 누르고 엔터를 두 번 눌러 빈 줄 두 개를 만듭니다. 위쪽 빈 줄에 /콜아웃 으로 콜아웃을 넣고 이 대시보드를 한 줄로 소개합니다.", None, "콜아웃 안에서는 엔터를 눌러도 밖으로 나오지 않습니다. 그래서 빈 줄을 미리 두 개 만듭니다. 제목 중간을 누르고 엔터를 누르면 제목이 둘로 나뉩니다. 그럴 때는 Ctrl + Z 로 되돌립니다."),
   ("바로가기 메뉴를 만듭니다. 콜아웃 아래에 남겨 둔 빈 줄을 누르고 /링크 를 입력해 '페이지 링크'를 고릅니다.", "d2-4_11_페이지링크_검색", None),
   ("'입사 지원'까지 입력하면 목록이 나옵니다. 이름 아래에 내 페이지 이름이 쓰인 것을 고릅니다. 바로가기가 한 줄 생깁니다.", None, None),
   ("엔터를 눌러 같은 방법으로 준비 업무, 자기소개·목표 관리도 넣습니다. 누르면 그 페이지로 바로 이동합니다.", None, None),
   ("지원 현황 보드를 위로 올리거나, 자신이 보기 편하게 페이지를 정리합니다. 블록 왼쪽의 점 여섯 개를 잡고 끌면 옮겨집니다.", None, None),
   ("완성본 예시입니다. 이 예시는 지원 현황 보드를 위로 올려 정리한 모습입니다.", "d2-5_03_완성본_대시보드_위", None),
   ("예시를 아래로 내린 모습입니다. 지원 현황 보드와 남은 준비 업무가 함께 보입니다.", "d2-5_04_완성본_대시보드_아래", None),
  ],
  check=["준비 업무를 대시보드에 불러오기 완료", "입사 지원 현황을 보드로 불러오기 완료", "남은 할 일만 보이게 필터 걸기 완료", "완료 체크 후 원본에서 확인 완료", "바로가기 메뉴 넣기 완료"]),

 dict(id="d2-5", day=2, no=5, title="개인 맞춤형 템플릿 완성", goal="지금까지 만든 페이지를 복제해서 내 것으로 고치고, 잠그고, 공유합니다.",
  steps=[
   ("사이드바에서 1일차부터 만들어 온 내 취업 준비 페이지를 엽니다. 입사 지원 현황과 준비 업무 표가 들어 있는 페이지입니다.", None, None),
   ("오른쪽 위 ··· 를 누르고 '복제'를 고릅니다.", "d2-5_10_메뉴_복제", None),
   ("잠시 기다리면 복제본이 열립니다. 이름 끝에 (1)이 붙어 있고, 사이드바에도 같은 이름의 페이지가 하나 더 생깁니다.", "d2-5_11_복제본", "표 두 개와 그 안의 자료도 함께 복제됩니다. 복제본에서 무엇을 고쳐도 원본은 바뀌지 않으니 마음껏 고쳐도 됩니다."),
   ("복제본의 제목을 눌러 '(1)'을 지우고 '○○의 취업 준비 실전'처럼 내 이름을 넣어 바꿉니다.", None, None),
   ("이제 내 것으로 고칩니다. 아이콘과 커버를 바꾸고, 콜아웃의 목표를 내 목표로 고칩니다.", None, None),
   ("입사 지원 현황의 예시 기업을 내가 관심 있는 기업으로 바꿉니다. 기업 이름 글자를 누르면 바로 고칠 수 있습니다. 지원 직무, 산업, 마감일도 고칩니다.", None, "지원할 기업을 아직 정하지 못했어도 괜찮습니다. 예시 기업을 그대로 두고 직무와 마감일만 바꿔 보거나, 관심 있는 업종의 기업 이름을 넣어 연습합니다."),
   ("필요 없는 줄은 지웁니다. 줄을 마우스 오른쪽 버튼으로 누르고 '휴지통으로 이동'을 고릅니다. 필요한 줄은 '+ 새 페이지'로 더합니다.", None, None),
   ("나머지는 자유롭게 고칩니다. 이번 주 할 일, 준비 업무, 블록의 순서를 내가 보기 편하게 정리합니다. 이틀 동안 배운 기능을 마음대로 써 봅니다.", None, None),
   ("자주 열 페이지이니 오른쪽 위 별 모양을 눌러 즐겨찾기에 넣습니다. 별이 노랗게 바뀌고, 사이드바에 '즐겨찾기' 묶음이 생깁니다.", None, None),
   ("다 고쳤으면 실수로 바뀌지 않게 잠급니다. ··· 를 누르고 '페이지 잠금'을 켭니다. 제목 줄에 '잠금' 표시가 생깁니다.", "d2-5_12_잠금", "잠그면 글과 구조는 고칠 수 없지만, 표의 체크나 진행 상태는 바꿀 수 있습니다. 다시 고치려면 ··· 에서 '페이지 잠금'을 끕니다. 잠긴 페이지는 휴지통으로 옮길 수 없습니다."),
   ("공유해 봅니다. 오른쪽 위 '공유'를 누릅니다. 이메일 칸에 주소를 입력하고 '초대'를 누르면 그 사람이 이 페이지를 볼 수 있습니다. '링크 복사'로 주소를 복사해 보낼 수도 있습니다.", None, "수업에서는 창만 확인하고 '초대'는 누르지 않습니다. 무료 요금제에서 워크스페이스에 사람이 한 명 더 추가되면 만들 수 있는 블록이 5,000개에서 1,000개로 줄어듭니다. '일반 사용 권한'이 '초대받은 사용자만'이면 링크를 받아도 초대된 사람만 볼 수 있습니다."),
   ("'게시' 탭에는 '웹에 게시'가 있습니다. 게시하면 링크를 가진 누구나 볼 수 있습니다. 포트폴리오처럼 공개할 페이지에 씁니다.", "d2-5_14_게시_탭", "취업 준비 페이지에는 개인 정보가 들어 있습니다. 수업에서는 화면만 확인하고 '게시'는 누르지 않습니다."),
   ("옆 사람과 서로 화면을 보여 주고, 어떻게 고쳤는지 이야기합니다. 이틀 동안 만든 내 취업 준비 시스템이 완성되었습니다.", "d2-5_03_완성본_대시보드_위", None),
  ],
  check=["페이지 복제 완료", "복제본 이름 바꾸기 완료", "내게 맞게 고치기 완료", "페이지 잠금 완료", "공유 창 열어 보고 옆 사람에게 보여 주기 완료"]),
]

# 먼저 알고 가기: 교시마다 (왜 배우는지, [(용어, 설명)])
LEARN = {
 "d1-1": ("노션은 메모, 문서, 표, 일정을 한곳에 모으는 도구입니다. 취업 준비 자료가 메모 앱, 엑셀, 달력에 흩어져 있으면 찾는 데 시간이 다 갑니다. 이틀 동안 그것을 한 페이지로 모읍니다.", [
   ("활용 사례", "정리할 것이 있는 곳이면 어디든 씁니다. 취업 준비(지원 현황, 자기소개서), 공부 기록, 가계부, 여행 계획, 모임 회의록이 대표적입니다."),
   ("워크스페이스", "내 노션 전체 공간입니다. 가입하면 하나가 만들어집니다."),
   ("페이지", "노션의 기본 단위입니다. 문서 한 장이면서, 다른 페이지를 담는 폴더 역할도 합니다."),
   ("화면 구성", "노션 화면은 두 부분입니다. ①은 사이드바이고, ②는 글을 쓰는 편집 영역입니다."),
   ("사이드바", "사진의 ①입니다. 왼쪽에 있는 페이지 목록이며, 내가 만든 페이지가 여기에 쌓입니다."),
   ("아이콘", "페이지 이름 앞에 붙는 그림입니다. 목록에서 페이지를 빨리 찾을 수 있게 해 줍니다."),
   ("자동 저장", "노션에는 저장 버튼이 없습니다. 글자를 입력하면 바로 저장되므로 따로 저장하지 않아도 됩니다."),
 ]),
 "d1-2": ("노션에서는 글 한 줄, 체크박스 하나, 상자 하나가 모두 '블록'입니다. 블록을 쌓아서 페이지를 만듭니다. 블록 다섯 가지만 알면 웬만한 페이지는 다 만들 수 있습니다.", [
   ("블록", "페이지를 이루는 조각입니다. 한 줄이 블록 하나이고, 왼쪽의 점 여섯 개를 잡아 끌면 순서를 바꿀 수 있습니다."),
   ("/ 메뉴", "빈 줄에서 / 를 입력하면 넣을 수 있는 블록 목록이 나옵니다. 노션에서 가장 많이 쓰는 키입니다."),
   ("제목 1·2·3", "글의 큰 제목, 중간 제목, 작은 제목입니다. 긴 페이지를 구역으로 나눌 때 씁니다."),
   ("할 일 목록", "체크박스가 붙은 줄입니다. 이번 주 할 일처럼 끝냈는지 표시할 때 씁니다."),
   ("콜아웃", "색이 들어간 상자입니다. 목표처럼 꼭 봐야 하는 내용을 눈에 띄게 할 때 씁니다."),
   ("토글", "접었다 펼 수 있는 줄입니다. 길지만 가끔만 보는 내용을 숨겨 둘 때 씁니다."),
   ("이미지·파일", "사진과 문서를 페이지에 직접 올리는 블록입니다. 증명사진, 이력서, 자격증 사본을 한곳에 모아 둘 때 씁니다."),
   ("하위 페이지", "페이지 안에 들어 있는 페이지입니다. 폴더 안에 폴더를 만드는 것과 같습니다."),
 ]),
 "d1-3": ("메뉴를 고르지 않고 기호만 입력해도 블록이 만들어집니다. 손이 키보드를 떠나지 않아서 훨씬 빠릅니다. 여기에 열 나누기, 구분선, 링크, 목차, 커버를 더하면 남에게 보여 줄 수 있는 페이지가 됩니다.", [
   ("빠른 입력", "## 를 입력하고 스페이스를 누르면 제목으로 바뀌는 것처럼, 기호만으로 블록을 만드는 방법입니다. 마크다운이라고도 부릅니다."),
   ("단축키", "마우스 대신 키보드로 명령을 내리는 방법입니다. 굵게, 되돌리기, 복제 세 가지만 알아도 속도가 달라집니다."),
   ("열 나누기", "화면을 좌우로 나누는 기능입니다. 강점과 보완할 점처럼 나란히 비교할 때 씁니다."),
   ("구분선", "내용을 나누는 가로줄입니다. --- 를 입력하면 만들어집니다."),
   ("웹 북마크", "인터넷 주소를 카드 모양으로 보여 주는 블록입니다. 채용 사이트나 포트폴리오 주소를 모아 둘 때 씁니다."),
   ("목차", "페이지 안의 제목을 자동으로 모아 주는 블록입니다. 누르면 그 제목으로 바로 이동합니다."),
   ("커버", "페이지 맨 위에 들어가는 긴 그림입니다. 페이지의 분위기를 정해 줍니다."),
 ]),
 "d1-4": ("일반 표는 글자를 칸에 넣는 것으로 끝납니다. 데이터베이스는 줄 하나하나가 페이지이고, 열마다 유형(날짜, 선택, 상태)이 있어서 걸러 보고 정렬하고 달력으로도 볼 수 있습니다. 지원 현황처럼 계속 늘어나고 상태가 바뀌는 자료는 데이터베이스로 만듭니다.", [
   ("데이터베이스", "같은 종류의 자료를 모아 둔 표입니다. 이번 수업에서는 지원할 기업 목록을 만듭니다."),
   ("행", "자료 하나를 뜻합니다. 기업 한 곳이 한 줄이고, 그 줄을 열면 페이지가 나옵니다."),
   ("속성", "표의 열입니다. 자료마다 기록할 항목을 정합니다."),
   ("텍스트 유형", "글자를 자유롭게 입력하는 유형입니다. 지원 직무에 씁니다."),
   ("선택 유형", "미리 정해 둔 보기 중 하나를 고르는 유형입니다. 산업에 씁니다. 오타가 생기지 않고 나중에 걸러 보기 쉽습니다."),
   ("상태 유형", "할 일, 진행 중, 완료 세 묶음으로 단계를 관리하는 유형입니다. 진행 상태에 씁니다."),
   ("날짜 유형", "달력에서 날짜를 고르는 유형입니다. 마감일에 쓰며, 캘린더 보기의 기준이 됩니다."),
 ]),
 "d1-5": ("자료는 한 번만 입력하고, 보는 방법만 바꿉니다. 같은 기업 목록을 표로 보면 전체가, 보드로 보면 단계가, 캘린더로 보면 마감이 보입니다.", [
   ("보기", "같은 자료를 보여 주는 방식입니다. 보기를 바꿔도 자료는 그대로입니다."),
   ("표 보기", "모든 항목을 한눈에 보는 방식입니다. 자료를 입력할 때 가장 편합니다."),
   ("보드 보기", "진행 상태별로 카드가 나뉘는 방식입니다. 카드를 끌어 옮기면 상태가 바뀝니다."),
   ("캘린더 보기", "날짜 속성을 기준으로 달력에 표시하는 방식입니다. 마감일을 놓치지 않게 해 줍니다."),
   ("보기 추가", "보기를 하나 더 만드는 기능입니다. 표는 그대로 두고 보드와 캘린더를 따로 만들 수 있습니다."),
   ("레이아웃 바꾸기", "지금 보고 있는 보기의 모양을 바꾸는 기능입니다. 보기가 늘어나지 않습니다."),
   ("상태 옵션", "상태 속성에 들어가는 단계 이름입니다. 기본 이름 대신 취업 단계로 바꿔서 씁니다."),
 ]),
 "d2-1": ("기업이 스무 곳을 넘으면 표만으로는 한눈에 안 들어옵니다. 지금 필요한 것만 골라 보고, 급한 순서로 세우고, 단계별로 묶으면 오늘 무엇을 할지가 보입니다.", [
   ("필터", "조건에 맞는 줄만 보여 주는 기능입니다. 나머지 줄은 지워진 것이 아니라 가려진 것입니다."),
   ("정렬", "줄의 순서를 정하는 기능입니다. 마감일을 오래된 날짜부터 정렬하면 급한 기업이 위로 올라옵니다."),
   ("그룹화", "값이 같은 줄끼리 묶어서 보여 주는 기능입니다. 진행 상태로 묶으면 단계별 표가 됩니다."),
   ("보기마다 따로", "필터, 정렬, 그룹은 설정한 보기에만 적용됩니다. 다른 보기는 바뀌지 않습니다."),
 ]),
 "d2-2": ("기업마다 준비할 일이 여러 개입니다. 할 일을 기업 표의 한 칸에 몰아 넣으면 관리가 안 됩니다. 할 일을 따로 표로 만들고 기업과 연결하면, 기업을 열었을 때 그 기업의 할 일이 함께 보입니다.", [
   ("관계형", "두 데이터베이스의 줄을 서로 잇는 속성입니다. 할 일 하나를 기업 하나에 연결합니다."),
   ("양방향", "한쪽에서 연결하면 반대쪽 표에도 열이 생기는 방식입니다. 기업 쪽에서도 할 일이 보입니다."),
   ("나눠 담기", "기업 정보는 기업 표에, 할 일은 할 일 표에 한 번씩만 입력합니다. 같은 내용을 두 번 입력하지 않아도 됩니다."),
 ]),
 "d2-3": ("기업을 분석할 때마다 같은 항목을 처음부터 만들면 시간이 아깝습니다. 양식을 한 번 만들어 두면 기업 페이지를 열 때 한 번 눌러서 불러옵니다.", [
   ("데이터베이스 템플릿", "새 줄(페이지)을 만들 때 미리 채워지는 양식입니다."),
   ("템플릿 편집 화면", "양식을 고치는 화면입니다. 위에 노란 띠가 보이면 실제 자료가 아니라 양식을 고치는 중입니다."),
   ("적용", "본문이 비어 있는 페이지를 열면 템플릿 이름이 보입니다. 이름을 누르면 양식이 들어옵니다."),
   ("기본 템플릿", "새 페이지를 만들 때 자동으로 들어오는 템플릿입니다. 매번 고르지 않아도 됩니다."),
 ]),
 "d2-4": ("대시보드는 새 자료를 만드는 것이 아닙니다. 이미 만든 데이터베이스를 원하는 모양으로 한 화면에 불러오는 것입니다. 아침에 이 페이지 하나만 열면 오늘 할 일이 보이게 합니다.", [
   ("원본", "자료가 실제로 들어 있는 데이터베이스입니다."),
   ("연결된 보기", "원본을 다른 페이지에서 보여 주는 창입니다. 이름 앞에 화살표(↗)가 붙습니다."),
   ("페이지 링크", "다른 페이지로 가는 바로가기입니다. 대시보드 맨 위에 모아 두면 메뉴가 됩니다."),
   ("함께 바뀜", "연결된 보기에서 내용을 고치면 원본도 바뀝니다. 복사본이 아니기 때문입니다."),
   ("보기별 필터", "대시보드에서는 '완료 안 된 것만'처럼 필터를 따로 걸 수 있습니다. 원본의 보기는 바뀌지 않습니다."),
 ]),
 "d2-5": ("마지막 시간에는 복제, 잠금, 공유 세 가지를 배웁니다. 지금까지 만든 페이지에는 예시 기업이 들어 있습니다. 이 페이지를 복제하면 원본은 그대로 두고 복제본을 마음껏 고쳐 볼 수 있습니다. 다 고친 뒤에는 실수로 바뀌지 않게 잠그고, 다른 사람에게 보여 줄 수 있게 공유합니다. 실제 취업 준비에 쓸 때도 같은 순서로 합니다.", [
   ("복제", "페이지를 통째로 하나 더 만드는 기능입니다. 안에 든 표와 자료도 함께 복제됩니다. 복제본을 고쳐도 원본은 바뀌지 않습니다."),
   ("잠금", "실수로 글이나 구조가 바뀌지 않게 막는 기능입니다. 표의 체크나 진행 상태는 잠근 뒤에도 바꿀 수 있습니다."),
   ("공유", "다른 사람이 내 페이지를 볼 수 있게 하는 기능입니다. 이메일로 초대하면 그 사람만 볼 수 있습니다."),
   ("링크 복사", "페이지 주소를 복사하는 기능입니다. 초대받은 사람이 이 주소로 들어옵니다."),
   ("웹에 게시", "링크를 가진 누구나 볼 수 있게 공개하는 기능입니다. 개인 정보가 있는 페이지에는 쓰지 않습니다."),
 ]),
}

# 먼저 알고 가기에 붙이는 사진: (교시, 용어) -> 사진
LEARN_IMG = {
 ("d1-1","화면 구성"):"k_01", ("d1-1","아이콘"):"k_02",
 ("d1-2","/ 메뉴"):"k_03", ("d1-2","할 일 목록"):"k_04", ("d1-2","콜아웃"):"k_05", ("d1-2","토글"):"k_06", ("d1-2","하위 페이지"):"k_07",
 ("d1-3","빠른 입력"):"k_08", ("d1-3","열 나누기"):"k_09", ("d1-3","커버"):"k_10", ("d1-3","구분선"):"k_28", ("d1-3","웹 북마크"):"k_26", ("d1-3","목차"):"k_27",
 ("d1-4","데이터베이스"):"k_11", ("d1-4","선택 유형"):"k_12", ("d1-4","상태 유형"):"k_13", ("d1-4","날짜 유형"):"k_14",
 ("d1-5","표 보기"):"k_11", ("d1-5","보드 보기"):"k_15", ("d1-5","캘린더 보기"):"k_16",
 ("d2-1","필터"):"k_17", ("d2-1","정렬"):"k_18", ("d2-1","그룹화"):"k_19",
 ("d2-2","관계형"):"k_20", ("d2-2","양방향"):"k_21",
 ("d2-3","데이터베이스 템플릿"):"k_22", ("d2-3","템플릿 편집 화면"):"k_23", ("d2-3","적용"):"k_24",
 ("d2-4","연결된 보기"):"k_25",
}

API_URL = os.environ.get("GUIDE_API_URL", "https://dhfesrdqegolxxjmtnek.supabase.co")
API_KEY = os.environ.get("GUIDE_API_KEY", "sb_publishable_peNjBBKUfWJEfqjA0aQiKg_ji20vdCD")

def esc(s): return html.escape(s, quote=True)

# 따라 하기 글에서 밑줄로 표시하고, 마우스를 올리거나 누르면 설명이 뜨는 낱말
GLOSS = {
 "워크스페이스": "내 노션 전체 공간. 가입하면 하나가 만들어집니다.",
 "사이드바": "화면 왼쪽의 페이지 목록.",
 "블록": "페이지를 이루는 조각. 한 줄이 블록 하나입니다.",
 "콜아웃": "색이 들어간 상자. 꼭 봐야 하는 내용을 눈에 띄게 할 때 씁니다.",
 "토글": "접었다 펼 수 있는 줄. 왼쪽 세모를 눌러 펼칩니다.",
 "하위 페이지": "페이지 안에 들어 있는 페이지. 폴더 안의 폴더와 같습니다.",
 "글머리 기호": "줄 앞에 점이 붙는 목록. - 와 스페이스로 만듭니다.",
 "체크박스": "누르면 체크되는 네모 칸. [] 와 스페이스로 만듭니다.",
 "구분선": "내용을 나누는 가로줄. --- 를 입력하면 만들어집니다.",
 "웹 북마크": "인터넷 주소를 카드 모양으로 보여 주는 블록.",
 "목차": "페이지 안의 제목을 자동으로 모아 주는 블록.",
 "커버": "페이지 맨 위에 들어가는 긴 그림.",
 "데이터베이스": "같은 종류의 자료를 모아 둔 표. 줄 하나하나가 페이지입니다.",
 "데이터 소스": "자료가 실제로 들어 있는 데이터베이스(원본).",
 "속성": "표의 열. 자료마다 기록할 항목입니다.",
 "보드 보기": "진행 상태별로 카드가 나뉘는 보기.",
 "캘린더 보기": "날짜를 기준으로 달력에 표시하는 보기.",
 "필터": "조건에 맞는 줄만 보여 주는 기능. 나머지는 지워지지 않고 가려집니다.",
 "정렬": "줄의 순서를 정하는 기능.",
 "그룹화": "값이 같은 줄끼리 묶어서 보여 주는 기능.",
 "레이아웃": "지금 보고 있는 보기의 모양(표, 보드, 캘린더 등).",
 "관계형": "두 데이터베이스의 줄을 서로 잇는 속성.",
 "양방향": "한쪽에서 연결하면 반대쪽 표에도 열이 생기는 방식.",
 "템플릿": "새 페이지를 만들 때 미리 채워지는 양식.",
 "페이지 링크": "다른 페이지로 가는 바로가기.",
 "즐겨찾기": "자주 쓰는 페이지를 사이드바 위쪽에 고정하는 기능.",
}
EXTRA = os.environ.get("EXTRA") == "1"   # 2일차 심화. 준비가 끝나기 전에는 preview.html 로만 만든다
if EXTRA:
    import extra
    S = sorted(extra.S, key=lambda x: x["no"]); LEARN.update(extra.LEARN); LEARN_IMG.update(extra.LEARN_IMG); GLOSS.update(extra.GLOSS)
_GTERMS = sorted(GLOSS, key=len, reverse=True)

def gloss(text, seen):
    """글을 안전한 HTML로 바꾸면서, 이 교시에서 처음 나온 낱말에만 설명을 붙인다."""
    out, i = [], 0
    while i < len(text):
        for t in _GTERMS:
            if text.startswith(t, i):
                if t in seen: out.append(esc(t))
                else:
                    seen.add(t)
                    out.append(f'<span class="term" tabindex="0" role="button" data-tip="{esc(GLOSS[t])}">{esc(t)}</span>')
                i += len(t); break
        else:
            out.append(esc(text[i])); i += 1
    return "".join(out)

missing = []
def section(s):
    out = [f'<section class="lesson" id="{s["id"]}">']
    out.append(f'<p class="eyebrow">{esc(s.get("eyebrow") or str(s["day"])+"일차 · "+str(s["no"])+"교시")}</p><h2>{esc(s["title"])}</h2>')
    out.append(f'<p class="goal"><b>이번 시간 목표</b>{esc(s["goal"])}</p>')
    why, terms = LEARN[s["id"]]
    out.append(f'<div class="learn"><h3>먼저 알고 가기</h3><p class="why">{esc(why)}</p><dl>')
    for t, d in terms:
        pic = LEARN_IMG.get((s["id"], t))
        if pic:
            from PIL import Image
            w, h = Image.open(f"img/{pic}.jpg").size
            shot = f'<button class="shot" type="button" aria-label="사진 크게 보기" style="max-width:min(100%,{w//2}px)"><img loading="lazy" width="{w}" height="{h}" src="img/{esc(pic)}.jpg" alt="{esc(t)} 화면"></button>'
        else: shot = ''
        out.append(f'<div><dt>{esc(t)}</dt><dd>{esc(d)}{shot}</dd></div>')
    out.append('</dl></div>')
    if s["steps"]: out.append(f'<h3 class="follow">{esc(s.get("steps_title") or "따라 하기")}</h3>')
    out.append('<ol class="steps">')
    seen = set()
    for i, st in enumerate(s["steps"], 1):
        txt, img, warn = st[:3]
        only = st[4] if len(st) > 4 else None
        out.append(f'<li class="step{" only-" + only if only else ""}"><div class="txt"><span class="num"></span><p>{gloss(txt, seen)}</p></div>')
        if len(st) > 3 and st[3]:
            out.append(f'<div class="prompt"><button type="button" class="cp">복사</button><pre>{esc(st[3])}</pre></div>')
        if warn: out.append(f'<p class="warn"><b>주의</b>{gloss(warn, seen)}</p>')
        if img:
            if not os.path.exists(os.path.join(HERE, "img", img + ".jpg")): missing.append(img)
            out.append(f'<button class="shot" type="button" aria-label="사진 크게 보기"><img loading="lazy" src="img/{esc(img)}.jpg" alt="{esc(txt)}"></button>')
        out.append('</li>')
    out.append('</ol>')
    if s.get("table"):
        t = s["table"]
        out.append(f'<div class="tablewrap"><h3>{esc(t["title"])}</h3><table><thead><tr>' + "".join(f"<th>{esc(h)}</th>" for h in t["head"]) + '</tr></thead><tbody>')
        for r in t["rows"]: out.append("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>")
        out.append('</tbody></table></div>')
    mo = s.get("more")
    if mo:
        out.append(f'<div class="mission"><p class="mtag">{esc(mo["tag"])}</p><h3>{esc(mo["title"])}</h3><p class="mask">{esc(mo["ask"])}</p>')
        out.append('<ol>' + "".join(f"<li>{esc(x)}</li>" for x in mo["steps"]) + '</ol>')
        if mo.get("notes"): out.append('<p class="mh">알아 둘 것</p><ul>' + "".join(f"<li>{esc(x)}</li>" for x in mo["notes"]) + '</ul>')
        out.append('</div>')
    m = s.get("mission")
    if m:
        out.append(f'<div class="mission"><p class="mtag">미션 · {esc(m["time"])}</p><h3>{esc(m["title"])}</h3><p class="mask">{esc(m["ask"])}</p>')
        out.append('<p class="mh">완성하면 이렇게 보입니다</p><ul>' + "".join(f"<li>{esc(x)}</li>" for x in m["look"]) + '</ul>')
        if m.get("img"):
            if not os.path.exists(os.path.join(HERE, "img", m["img"] + ".jpg")): missing.append(m["img"])
            out.append(f'<button class="shot" type="button" aria-label="사진 크게 보기"><img loading="lazy" src="img/{esc(m["img"])}.jpg" alt="{esc(m["title"])} 완성 모습"></button>')
        if m.get("hints"):
            out.append('<details><summary>막히면 눌러서 힌트 보기</summary><ol>' + "".join(f"<li>{esc(x)}</li>" for x in m["hints"]) + '</ol></details>')
        out.append('</div>')
    if s.get("bank"):
        out.append('<div class="bank">' + "".join(f'<div class="bk"><span class="lv lv{lv}">{"★"*lv}</span><b>{esc(t)}</b><p>{esc(d)}</p></div>' for lv, t, d in s["bank"]) + '</div>')
    out.append('<div class="check"><h3>여기까지 되었습니까?</h3>')
    for j, c in enumerate(s["check"]):
        k = f'{s["id"]}-{j}'
        out.append(f'<label><input type="checkbox" data-k="{k}"><span>{esc(c)}</span></label>')
    out.append('<p class="rescue">다 했으면 모두 체크해 주시기 바랍니다. 위쪽 띠에 반영됩니다. 다 하지 못했어도 괜찮습니다. 손을 들어 주시기 바랍니다.</p></div>' if not EXTRA else '<p class="rescue">다 했으면 모두 체크해 주시기 바랍니다. 위쪽 띠에 반영됩니다.</p></div>')
    out.append('</section>')
    return "\n".join(out)

LESSONS = [dict(id=x["id"], n=len(x["check"]), label=x.get("label") or f'{x["day"]}일차 {x["no"]}교시', short=f'{x["day"]}-{x["no"]}') for x in S]
nav = []
for d in ((3,) if EXTRA else (1, 2)):
    nav.append(f'<p class="navday">{"2일차 · 새로 배우는 것" if d == 3 else str(d) + "일차"}</p>')
    for s in S:
        if s["day"] == d:
            nav.append(f'<a href="#{s["id"]}"><span>{s["no"]}</span>{esc(s["title"])}</a>')

CSS = """
.prompt{position:relative;margin:10px 0 4px 44px;background:#1f1d1a;color:#f6f3ec;border-radius:12px;padding:14px 16px 14px}.prompt pre{margin:0;white-space:pre-wrap;word-break:keep-all;font:15.5px/1.7 inherit;font-family:inherit;padding-right:64px}.prompt .cp{position:absolute;top:10px;right:10px;border:1px solid #6b665e;background:#2e2b27;color:#fff;border-radius:8px;padding:4px 12px;font-size:14px;cursor:pointer}@media(max-width:700px){.prompt{margin-left:0}}
:root{--bg:#fbfaf7;--ink:#1f1d1a;--sub:#6b665e;--line:#e6e2da;--card:#fff;--acc:#d9480f;--accbg:#fff1e8;--warn:#8a5a00;--warnbg:#fff7df}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:calc(var(--bar) + 16px)}
:root{--bar:0px}body.live{--bar:48px}
.bar{display:none}body.live .bar{display:flex;position:sticky;top:0;z-index:5;height:48px;align-items:center;gap:14px;padding:0 18px;background:var(--ink);color:#fff;font-size:15px}
.bar .dot{width:9px;height:9px;border-radius:50%;background:#51cf66;flex:none}
.bar b{font-weight:700}.bar .now{display:flex;align-items:center;gap:10px;min-width:0;flex:1}
.bar .now span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bar .meter{flex:1;max-width:220px;height:8px;border-radius:4px;background:rgba(255,255,255,.2);overflow:hidden}
.bar .meter i{display:block;height:100%;width:0;background:#ffa94d;transition:width .4s}
.bar button{font:inherit;font-size:14px;color:#fff;background:rgba(255,255,255,.14);border:0;border-radius:8px;padding:6px 12px;cursor:pointer;white-space:nowrap}
.bar button:hover{background:rgba(255,255,255,.26)}.bar .me{white-space:nowrap;opacity:.85}
.learn{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px 22px;margin:0 0 30px}
.learn .why{margin:0 0 14px;max-width:70ch}
.learn dl{margin:0;display:grid;gap:0}.learn dl div{display:grid;grid-template-columns:150px minmax(0,1fr);gap:14px;padding:9px 0;border-top:1px solid var(--line)}
.learn dd .shot{margin:10px 0 2px}.learn dd .shot img{aspect-ratio:auto}.learn dt{font-weight:700}.learn dd{margin:0;color:#3d3a35}
h3.follow{margin:0;font-size:20px}
.box{border:0;border-radius:16px;padding:26px;background:#fff;color:var(--ink);width:min(92vw,400px)}
.box h2{font-size:22px;margin:0 0 6px}.box p{margin:0 0 16px;color:var(--sub);font-size:15px}
.box label{display:block;font-size:14px;font-weight:700;margin:12px 0 4px}
.box input{width:100%;font:inherit;font-size:18px;padding:10px 12px;border:1px solid #cfc9be;border-radius:10px}
.box .go{width:100%;margin-top:18px;font:inherit;font-size:17px;font-weight:700;color:#fff;background:var(--acc);border:0;border-radius:10px;padding:12px;cursor:pointer}
.box .err{color:#c92a2a;font-size:14.5px;min-height:1.4em;margin:10px 0 0}
.board{width:min(96vw,560px);max-height:90vh;overflow:auto}
.board .top{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px 12px;margin-bottom:14px}.board .top h2{margin:0;white-space:nowrap}.board .top span{white-space:nowrap}
.board .x{font:inherit;border:1px solid var(--line);background:#fff;border-radius:8px;padding:6px 12px;cursor:pointer}
.board details{border:1px solid var(--line);border-radius:10px;margin:0 0 8px;background:#fff}
.board summary{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:11px 14px;cursor:pointer;font-weight:700;list-style:none}
.board summary::-webkit-details-marker{display:none}.board summary::before{content:'▸';color:var(--sub);margin-right:8px}.board details[open] summary::before{content:'▾'}
.board summary .lt{flex:1}.board summary .ct{font-weight:400;color:var(--sub);white-space:nowrap}.board summary .ct b{color:var(--ink)}
.board details.all summary .ct b{color:#2b8a3e}.board details.cur{border-color:var(--acc)}
.board ul{list-style:none;margin:0;padding:0 14px 8px}.board li{display:flex;justify-content:space-between;gap:12px;padding:7px 0;border-top:1px solid var(--line);font-size:15.5px}
.board li .st{white-space:nowrap}.board li.ok .st{color:#2b8a3e;font-weight:700}.board li.mid .st{background:#fff3bf;border-radius:6px;padding:0 8px}.board li.no .st{color:#b5afa5}.board li.mine .nk{color:var(--acc);font-weight:700}
.board .empty{color:var(--sub);padding:8px 0}
body{margin:0;background:var(--bg);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Pretendard","Malgun Gothic",sans-serif;font-size:17px;line-height:1.65;word-break:keep-all}
.wrap{display:grid;grid-template-columns:260px minmax(0,1fr);max-width:1240px;margin:0 auto}
nav{position:sticky;top:var(--bar);align-self:start;height:calc(100vh - var(--bar));overflow:auto;padding:28px 18px;border-right:1px solid var(--line)}
nav h1{font-size:19px;line-height:1.35;margin:0 0 4px}nav .sub{color:var(--sub);font-size:13.5px;margin:0 0 18px}
.navday{font-size:12.5px;color:var(--sub);font-weight:700;letter-spacing:.04em;margin:18px 0 6px}
nav a{display:flex;gap:10px;align-items:center;padding:8px 10px;border-radius:8px;color:var(--ink);text-decoration:none;font-size:15px}
nav a span{flex:none;width:22px;height:22px;border-radius:50%;background:var(--line);font-size:12.5px;font-weight:700;display:grid;place-items:center}
nav a:hover,nav a.on{background:var(--accbg)}nav a.on span{background:var(--acc);color:#fff}
main{padding:36px 40px 120px;min-width:0}
.hero{border-bottom:1px solid var(--line);padding-bottom:28px;margin-bottom:8px}
.hero h1{font-size:34px;line-height:1.25;margin:0 0 10px;letter-spacing:-.01em}.hero p{margin:0;color:var(--sub);max-width:60ch}
.how{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:22px}
.how div{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px;font-size:15px}
.how b{display:block;margin-bottom:2px}
.intro{padding:44px 0 36px;border-bottom:1px solid var(--line);scroll-margin-top:var(--bar)}
.ipart{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 22px;margin:0 0 14px}
.ipart h3{display:flex;gap:10px;align-items:center;font-size:19px;margin:0 0 8px}.ipart h3 span{flex:none;width:26px;height:26px;border-radius:50%;background:var(--acc);color:#fff;font-size:14px;display:grid;place-items:center}
.ipart h4{font-size:16px;margin:16px 0 4px}.ipart ul{margin:0;padding-left:20px;max-width:72ch}.ipart li{margin:4px 0}
.ipart .lead{margin:0 0 12px;font-weight:700;max-width:68ch}.cmpwrap{overflow-x:auto}
table.cmp{width:100%;min-width:560px;font-size:15.5px}table.cmp td:first-child{font-family:inherit;font-weight:700;white-space:nowrap}table.cmp td:nth-child(2){color:var(--sub);min-width:150px}
.intro .src{color:var(--sub);font-size:13.5px;margin:6px 0 0}
.lesson{padding:52px 0 8px;border-bottom:1px solid var(--line)}
.eyebrow{margin:0;color:var(--acc);font-weight:700;font-size:14px}
h2{font-size:28px;margin:2px 0 14px;letter-spacing:-.01em}
.goal{background:var(--accbg);border-radius:12px;padding:14px 18px;margin:0 0 14px}.goal b{display:block;font-size:13px;color:var(--acc)}
.steps{list-style:none;padding:0;margin:26px 0 0;counter-reset:stp}.step{counter-increment:stp}.num::before{content:counter(stp)}
body.ai-claude .only-gpt,body.ai-gpt .only-claude{display:none}
body.ai-claude td:first-child,body.ai-gpt td:first-child{font-family:inherit;white-space:normal;font-weight:600}
.aisel{display:inline-flex;align-items:center;gap:6px;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:5px 6px 5px 14px;font-size:15px;margin-top:14px}.aisel span{color:var(--sub);margin-right:4px}.aisel button{border:0;background:transparent;color:var(--ink);font:inherit;font-weight:600;padding:6px 16px;border-radius:999px;cursor:pointer}.aisel button[aria-pressed="true"]{background:var(--acc);color:#fff}
.aisel.float{position:fixed;right:16px;bottom:16px;z-index:6;box-shadow:0 6px 20px rgba(0,0,0,.14);margin:0}@media(max-width:700px){.aisel.float span{display:none}.aisel.float{padding:3px;font-size:13px;right:10px;bottom:10px;opacity:.94}.aisel.float button{padding:5px 11px}body.ai-claude main,body.ai-gpt main{padding-bottom:72px}}
.step{margin:0 0 34px}
.txt{display:flex;gap:12px;align-items:flex-start}
.num{flex:none;width:30px;height:30px;border-radius:50%;background:var(--ink);color:#fff;font-weight:700;font-size:15px;display:grid;place-items:center;margin-top:1px}
.txt p{margin:0;font-size:18px;max-width:64ch}
.warn{margin:10px 0 0 42px;background:var(--warnbg);color:var(--warn);border-radius:10px;padding:10px 14px;font-size:15.5px;max-width:64ch}
.warn b{margin-right:8px}
.shot{display:block;margin:14px 0 0 42px;padding:0;border:1px solid var(--line);border-radius:12px;overflow:hidden;background:#fff;cursor:zoom-in;max-width:calc(100% - 42px)}
.shot img{display:block;width:100%;height:auto;aspect-ratio:16/10}
.term{border-bottom:2px dotted var(--acc);cursor:help;border-radius:2px}.term:hover,.term:focus,.term.on{background:var(--accbg);outline:0}
#tip{position:fixed;z-index:60;display:none;max-width:min(340px,calc(100vw - 24px));background:#22201c;color:#fff;font-size:15px;line-height:1.55;padding:10px 13px;border-radius:10px;box-shadow:0 6px 20px rgba(0,0,0,.22);pointer-events:none}
#tip b{display:block;font-size:13px;color:#ffb38a;margin-bottom:2px}
.shot:focus-visible,nav a:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
.tablewrap{margin:8px 0 28px 42px;overflow-x:auto}h3{font-size:17px;margin:0 0 10px}
table{border-collapse:collapse;font-size:16px;min-width:340px}th,td{border:1px solid var(--line);padding:8px 14px;text-align:left;background:#fff}th{background:#f3f0ea}
td:first-child{font-family:ui-monospace,SFMono-Regular,Menlo,monospace}
.check{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px 22px;margin:8px 0 40px}
.check label{display:flex;gap:12px;align-items:center;padding:7px 0;font-size:17px;cursor:pointer}
.check input{width:22px;height:22px;accent-color:var(--acc);flex:none}
.check input:checked+span{color:var(--sub);text-decoration:line-through}
.rescue{margin:10px 0 0;color:var(--sub);font-size:15px}
.teacher{display:flex;flex-wrap:wrap;gap:4px 16px;align-items:center;margin:0 0 14px;font-size:15px;color:#555}.teacher b{color:#222}.teacher a{color:inherit;text-decoration:underline;text-underline-offset:3px}
.mission{background:#f1f6ff;border:2px solid #3b6fd8;border-radius:14px;padding:20px 22px;margin:8px 0 28px}
.mission .mtag{margin:0;color:#2b55b0;font-weight:700;font-size:14px}.mission h3{font-size:21px;margin:2px 0 8px}.mission .mask{margin:0 0 12px;font-size:18px;max-width:64ch}
.mission .mh{margin:0 0 4px;font-weight:700;font-size:15px}.mission ul,.mission ol{margin:0 0 6px;padding-left:22px;max-width:68ch}.mission li{margin:4px 0}
.mission .shot{margin:12px 0 0;max-width:100%}.mission details{margin-top:12px;border-top:1px solid #c9d8f5;padding-top:10px}.mission summary{cursor:pointer;font-weight:700;color:#2b55b0}.mission details ol{margin-top:8px}
.bank{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:8px 0 28px}.bk{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.bk b{display:block;margin:2px 0 4px}.bk p{margin:0;color:#3d3a35;font-size:15.5px}.lv{font-size:13px;letter-spacing:1px;color:#e8590c}
@media (max-width:860px){.bank{grid-template-columns:1fr}}
#zoom{border:0;padding:0;background:transparent;max-width:96vw;max-height:96vh}dialog::backdrop{background:rgba(20,18,15,.82)}
#zoom img{display:block;max-width:96vw;max-height:92vh;border-radius:10px;cursor:zoom-out}
@media (max-width:860px){.wrap{display:block}nav{position:static;height:auto;border-right:0;border-bottom:1px solid var(--line);padding:18px 16px}
 nav .links{display:flex;gap:6px;overflow-x:auto;padding-bottom:6px}nav a{flex:none;white-space:nowrap;border:1px solid var(--line)}.navday{flex:none;align-self:center;margin:0 4px 0 8px}
 main{padding:22px 16px 90px}.hero h1{font-size:26px}.how{grid-template-columns:1fr}h2{font-size:23px}
 .shot,.warn,.tablewrap{margin-left:0;max-width:100%}.learn dl div{grid-template-columns:1fr;gap:2px}.bar .me,.bar .meter{display:none}.txt p{font-size:17px}}
"""

JS = """
const tip=document.createElement('div');tip.id='tip';tip.setAttribute('role','tooltip');document.body.appendChild(tip);let tipOn=null;
let tipAt=0;function tipShow(el){if(tipOn!==el)tipAt=Date.now();tipOn=el;document.querySelectorAll('.term.on').forEach(e=>e.classList.remove('on'));el.classList.add('on');tip.textContent='';const b=document.createElement('b');b.textContent=el.textContent;tip.append(b,el.dataset.tip);tip.style.display='block';const r=el.getBoundingClientRect(),w=tip.offsetWidth,h=tip.offsetHeight;let x=Math.min(Math.max(12,r.left),innerWidth-w-12),y=r.bottom+8;if(y+h>innerHeight-8)y=r.top-h-8;tip.style.left=x+'px';tip.style.top=Math.max(8,y)+'px';}
function tipHide(){if(tipOn)tipOn.classList.remove('on');tipOn=null;tip.style.display='none';}
document.querySelectorAll('.term').forEach(el=>{el.addEventListener('mouseenter',()=>tipShow(el));el.addEventListener('mouseleave',tipHide);el.addEventListener('focus',()=>tipShow(el));el.addEventListener('blur',tipHide);el.addEventListener('click',e=>{e.stopPropagation();(tipOn===el&&Date.now()-tipAt>400)?tipHide():tipShow(el);});});
document.addEventListener('click',tipHide);addEventListener('scroll',tipHide,{passive:true});
const dlg=document.querySelector('#zoom'),big=dlg.querySelector('img');
document.querySelectorAll('.shot').forEach(b=>b.addEventListener('click',()=>{big.src=b.querySelector('img').src;big.alt=b.querySelector('img').alt;dlg.showModal();}));
dlg.addEventListener('click',()=>dlg.close());
document.querySelectorAll('.cp').forEach(b=>b.addEventListener('click',async()=>{const x=b.parentElement.querySelector('pre').textContent;try{await navigator.clipboard.writeText(x);}catch(e){const r=document.createRange();r.selectNodeContents(b.parentElement.querySelector('pre'));const s=getSelection();s.removeAllRanges();s.addRange(r);document.execCommand('copy');}b.textContent='복사됨';setTimeout(()=>b.textContent='복사',1500);}));
(function(){const AK='notion-guide-ai';let ai='claude';try{ai=localStorage.getItem(AK)||'claude'}catch(e){}const bs=[...document.querySelectorAll('.aisel button')];function set(v){ai=v;document.body.classList.toggle('ai-claude',v==='claude');document.body.classList.toggle('ai-gpt',v==='gpt');bs.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.ai===v)));try{localStorage.setItem(AK,v)}catch(e){}}if(bs.length){set(ai);bs.forEach(b=>b.addEventListener('click',()=>set(b.dataset.ai)));}})();
const K='notion-guide-check';let st={};try{st=JSON.parse(localStorage.getItem(K)||'{}')}catch(e){}
const boxes=[...document.querySelectorAll('.check input')];
function paint(){boxes.forEach(i=>i.checked=!!st[i.dataset.k]);}
function keep(){try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}}
paint();
const links=[...document.querySelectorAll('nav a')];let cur=LESSONS[0].id;
const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){cur=e.target.id;links.forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+cur));draw();}})},{rootMargin:'-20% 0px -70% 0px'});
document.querySelectorAll('.lesson').forEach(s=>io.observe(s));

/* 함께 보는 접속 현황 */
const LIVE=!!API,MK='notion-guide-me';let me=null,people=[];
try{me=JSON.parse(localStorage.getItem(MK)||'null')}catch(e){}
const $=id=>document.getElementById(id);
async function rpc(fn,body){
  const h={'Content-Type':'application/json',apikey:KEY};if(!KEY.startsWith('sb_'))h.Authorization='Bearer '+KEY;
  const r=await fetch(API+'/rest/v1/rpc/'+fn,{method:'POST',headers:h,body:JSON.stringify(body)});
  const j=await r.json().catch(()=>null);if(!r.ok)throw new Error((j&&j.message)||'error');return j;
}
function doneOf(p,id){return (p.done&&p.done[id])||0;}
function draw(){
  if(!LIVE)return;const L=LESSONS.find(l=>l.id===cur)||LESSONS[0];
  const n=people.length,ok=people.filter(p=>doneOf(p,L.id)>=L.n).length;
  $('cnt').textContent=n;$('nowtxt').textContent=L.label+' 다 한 사람 '+ok+' / '+n+'명';
  $('fill').style.width=(n?Math.round(ok/n*100):0)+'%';$('me').textContent=me?me.nick+' 님':'';
  if($('board').open)table();
}
const opened=new Set();let boardInit=false;
function table(){
  const g=$('grid');if(!boardInit){opened.add(cur);boardInit=true;}g.textContent='';const n=people.length;
  LESSONS.forEach(l=>{const ok=people.filter(p=>doneOf(p,l.id)>=l.n).length;
    const d=document.createElement('details');d.open=opened.has(l.id);d.className=(l.id===cur?'cur ':'')+(n&&ok===n?'all':'');
    d.addEventListener('toggle',()=>{d.open?opened.add(l.id):opened.delete(l.id);});
    const sm=document.createElement('summary'),lt=document.createElement('span'),ct=document.createElement('span'),b=document.createElement('b');
    lt.className='lt';lt.textContent=l.label;ct.className='ct';b.textContent=ok+'명';ct.append(n+'명 중 ',b,' 완료');sm.append(lt,ct);d.appendChild(sm);
    const ul=document.createElement('ul');
    people.forEach(p=>{const c=doneOf(p,l.id),li=document.createElement('li'),nk=document.createElement('span'),st=document.createElement('span');
      li.className=(c>=l.n?'ok':(c?'mid':'no'))+(me&&p.nick===me.nick?' mine':'');nk.className='nk';nk.textContent=p.nick;
      st.className='st';st.textContent=c>=l.n?'완료':(c?c+' / '+l.n:'시작 전');li.append(nk,st);ul.appendChild(li);});
    if(!n){const li=document.createElement('li');li.className='empty';li.textContent='아직 들어온 사람이 없습니다.';ul.appendChild(li);}
    d.appendChild(ul);g.appendChild(d);});
  $('sum').textContent='들어온 사람 '+n+'명';
}
async function pull(){
  if(!LIVE||document.hidden)return;
  try{const s=await rpc('nc_state',{p_token:me?me.token:null});people=s.people||[];
    if(me&&s.mine){st={};s.mine.forEach(k=>st[k]=true);keep();paint();}
    if(me&&s.mine===null){me=null;localStorage.removeItem(MK);ask();}
    draw();}catch(e){}
}
function ask(){if(!$('login').open)$('login').showModal();}
if(LIVE){
  document.body.classList.add('live');
  $('form').addEventListener('submit',async ev=>{ev.preventDefault();
    const nick=$('nick').value.trim(),pin=$('pin').value.trim();
    if(nick.length<1||nick.length>12){$('err').textContent='닉네임은 1~12자로 입력해 주시기 바랍니다.';return;}
    if(!/^[0-9]{4}$/.test(pin)){$('err').textContent='비밀번호는 숫자 4자리입니다.';return;}
    $('err').textContent='';
    try{const r=await rpc('nc_join',{p_nick:nick,p_pin:pin});me={nick:r.nick,token:r.token};localStorage.setItem(MK,JSON.stringify(me));$('login').close();$('pin').value='';pull();}
    catch(e){$('err').textContent=e.message==='wrong_pin'?'이미 있는 닉네임입니다. 비밀번호가 다르면 다른 닉네임을 사용해 주시기 바랍니다.':'연결되지 않았습니다. 잠시 뒤 다시 눌러 주시기 바랍니다.';}
  });
  $('login').addEventListener('cancel',e=>e.preventDefault());
  $('open').addEventListener('click',()=>{opened.clear();opened.add(cur);boardInit=true;table();$('board').showModal();});
  $('close').addEventListener('click',()=>$('board').close());
  $('out').addEventListener('click',()=>{me=null;localStorage.removeItem(MK);$('board').close();ask();});
  if(!me)ask();pull();setInterval(pull,5000);document.addEventListener('visibilitychange',pull);
}
boxes.forEach(i=>i.addEventListener('change',async()=>{st[i.dataset.k]=i.checked;keep();
  if(LIVE&&me){try{await rpc('nc_check',{p_token:me.token,p_key:i.dataset.k,p_on:i.checked});pull();}catch(e){}}}));
"""


def _ul(items): return '<ul>'+''.join(f'<li>{esc(x)}</li>' for x in items)+'</ul>'
INTRO_PARTS = [
 ("노션은 무엇인가", _ul([
   "메모, 문서, 표, 일정, 할 일을 한 곳에서 만드는 도구입니다.",
   "한글·워드(문서), 엑셀(표), 달력 앱, 메모 앱을 따로 쓰던 일을 페이지 하나에서 합니다.",
   "모든 내용은 '블록'이라는 조각으로 되어 있어, 레고처럼 쌓고 옮겨서 원하는 모양을 만듭니다."])),
 ("어떻게 만들어졌는가", _ul([
   "2013년 미국 샌프란시스코에서 이반 자오 등이 시작했습니다.",
   "출발점은 \"코딩을 몰라도 누구나 자기에게 맞는 도구를 직접 만들 수 있게 하자\"는 생각입니다.",
   "초기에 자금난을 겪었고, 2016년 8월에 첫 버전(1.0)을 내놓았습니다.",
   "2018년 3월에 2.0을 내놓았습니다. 이때 직원은 10명이 안 됐습니다."])),
 ("왜 유명해졌는가", _ul([
   "2019년 9월 사용자 100만 명에서 2021년 10월 2,000만 명으로, 2년 만에 20배가 됐습니다.",
   "2020년 5월, 무료 요금제의 블록 수 제한(1,000개)을 없앴습니다. 혼자 쓰는 사람은 사실상 무료가 됐습니다.",
   "같은 시기에 재택근무와 온라인 수업이 늘면서, 링크 하나로 문서를 같이 보는 도구가 필요해졌습니다.",
   "사용자가 만든 템플릿을 서로 나누는 문화가 퍼졌습니다. 잘 만든 페이지를 복제해서 바로 쓸 수 있습니다.",
   "회사 가치는 2020년 1월 20억 달러에서 2021년 10월 100억 달러로 평가받았습니다.",
   "2023년 2월 노션 AI, 2024년 1월 노션 캘린더를 내놓았습니다."])),
 ("비슷한 서비스와 무엇이 다른가",
   '<p class="lead">기록하는 도구는 많지만, 기록과 표(데이터베이스)를 한 페이지에서 같이 다루는 것이 노션의 자리입니다.</p>'
   '<div class="cmpwrap"><table class="cmp"><tr><th>서비스</th><th>성격</th><th>노션과 다른 점</th></tr>'
   + ''.join(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>' for a,b,c in [
     ("에버노트","기록을 모아 두는 메모장","모으고 찾는 데 강합니다. 노션은 모은 것을 표·보드·달력으로 정리하고 서로 연결합니다."),
     ("원노트","공책처럼 자유롭게 쓰는 필기장","손글씨와 자유 배치에 강합니다. 노션은 손글씨는 약하지만 자료를 구조로 관리합니다."),
     ("옵시디언","내 컴퓨터에 저장하는 개인 지식 노트","인터넷 없이 쓰고 메모끼리 잇는 데 강합니다. 노션은 링크로 공유하고 여럿이 같이 쓰기 쉽습니다."),
     ("에어테이블","표(데이터베이스) 전문 도구","표 기능은 더 강합니다. 노션은 표 옆에 글과 문서를 함께 씁니다."),
     ("컨플루언스","회사용 문서 저장소","큰 조직의 문서 관리에 맞습니다. 노션은 개인도 무료로 시작하고 꾸미기 쉽습니다."),
     ("구글 문서·드라이브","파일과 폴더로 관리","파일 단위로 나뉩니다. 노션은 페이지 안에 페이지가 이어져 한 흐름으로 봅니다.")])
   + '</table></div><h4>노션이 고른 자리</h4>' + _ul([
     "문서 도구와 표 도구의 중간입니다. 글도 쓰고 자료도 관리합니다.",
     "개인이 무료로 시작해서, 그대로 팀과 회사에서도 씁니다.",
     "꾸미기가 쉬워 포트폴리오처럼 남에게 보여 주는 페이지로도 씁니다."])
   + '<h4>노션이 약한 곳</h4>' + _ul([
     "인터넷이 없으면 쓰기 불편합니다. (옵시디언이 강한 부분)",
     "손글씨 필기는 약합니다. (원노트가 강한 부분)",
     "자료가 아주 많고 계산이 복잡하면 표 전문 도구나 엑셀이 낫습니다."])),
 ("왜 쓰는가", _ul([
   "흩어진 자료가 한 곳에 모입니다. 채용 공고, 자기소개서, 일정, 할 일을 따로 찾지 않습니다.",
   "같은 자료를 표·보드·달력으로 바꿔 봅니다. 한 번 입력하면 여러 모양으로 봅니다.",
   "저장 버튼이 없습니다. 입력하면 바로 저장되고, 휴대폰과 노트북에서 같은 내용이 보입니다.",
   "링크 하나로 다른 사람에게 보여 줍니다. 포트폴리오를 파일로 보내지 않아도 됩니다."])),
 ("어떻게 활용하는가", _ul([
   "취업 준비: 지원 현황 관리, 기업 분석, 면접 질문 정리, 포트폴리오 페이지",
   "공부: 강의 노트, 자격증 일정, 독서 기록",
   "생활: 가계부, 여행 계획, 습관 기록",
   "회사: 회의록, 업무 매뉴얼, 프로젝트 일정, 신입 안내 문서",
   "노션을 업무 도구로 쓰는 회사에 들어가면 이번에 익힌 것이 그대로 이어집니다."])),
 ("이틀 동안 만드는 것", _ul([
   "1일차: 페이지와 블록을 익히고, 입사 지원 현황 표를 만듭니다.",
   "2일차: 표끼리 연결하고, 템플릿을 만들고, My Career Dashboard로 모읍니다."])),
]
INTRO = ('<section class="intro" id="intro"><p class="eyebrow">시작하기 전에</p><h2>노션은 어떤 도구인가</h2>'
  + ''.join(f'<div class="ipart"><h3><span>{i}</span>{esc(t)}</h3>{b}</div>' for i,(t,b) in enumerate(INTRO_PARTS,1))
  + '<p class="src">연도와 숫자는 2026-12-01에 영문 위키백과와 노션 회사 소개 페이지에서 확인한 값입니다.</p></section>')
if EXTRA: INTRO = ""
else: nav.insert(0, '<a href="#intro"><span>0</span>시작하기 전에</a>')

BANK_HTML = ""
if EXTRA:
    BANK_HTML = ('<section class="intro" id="bank"><p class="eyebrow">2일차 · 빨리 끝낸 사람</p><h2>도전 과제 모음</h2>'
      '<p class="goal"><b>쓰는 방법</b>교시가 일찍 끝나면 여기서 하나를 골라서 합니다. 방법은 알려 드리지 않습니다. 별이 많을수록 어렵습니다.</p>'
      '<div class="bank">' + "".join(f'<div class="bk"><span class="lv">{"★"*lv}</span><b>{esc(t)}</b><p>{esc(d)}</p></div>' for lv, t, d in extra.BANK) + '</div></section>')
    def _cell(c):
        if isinstance(c, str) and c.startswith("https://"):
            return f'<a href="{esc(c)}" target="_blank" rel="noopener">{esc(c.split("//",1)[1].rstrip("/"))}</a>'
        return esc(c)
    def _read(R):
        parts = [f'<section class="intro" id="{R["id"]}"><p class="eyebrow">{esc(R["eyebrow"])}</p><h2>{esc(R["title"])}</h2><p class="goal">{esc(R["lead"])}</p>']
        for tb in R["tables"]:
            parts.append(f'<div class="tablewrap"><h3>{esc(tb["title"])}</h3><table><thead><tr>' + "".join(f"<th>{esc(h)}</th>" for h in tb["head"]) + '</tr></thead><tbody>'
                         + "".join("<tr>" + "".join(f"<td>{_cell(c)}</td>" for c in r) + "</tr>" for r in tb["rows"]) + '</tbody></table></div>')
        parts.append('<ul>' + "".join(f"<li>{esc(n)}</li>" for n in R["notes"]) + '</ul></section>')
        return "".join(parts)
    R = getattr(extra, "READ", None)
    if R:
        BANK_HTML = _read(R) + BANK_HTML
        nav.append(f'<a href="#{R["id"]}"><span>읽</span>{esc(R["nav"])}</a>')
    nav.append('<a href="#bank"><span>+</span>도전 과제 모음</a>')
    A = getattr(extra, "APPX", None)
    if A:
        BANK_HTML = BANK_HTML + _read(A)
        nav.append(f'<a href="#{A["id"]}"><span>부</span>{esc(A["nav"])}</a>')
    nav.append('<p class="navday">1일차</p><a href="./"><span>←</span>어제 내용 다시 보기</a>')
SUB = "따라 하기 가이드 · 2일차" if EXTRA else "따라 하기 가이드 · 2일 10교시"
HERO = ('<header class="hero"><p class="teacher"><b>강사 이승엽</b><a href="tel:01031471113">010 3147 1113</a><a href="mailto:deanlee1113@gmail.com">deanlee1113@gmail.com</a></p><h1>2일차,<br>AI에게 시켜서 만드는 노션</h1><p>오늘은 AI에게 말로 시켜서 노션을 만듭니다. 검은 칸의 프롬프트는 복사 버튼으로 복사해 AI 채팅 칸에 붙여 넣습니다. 먼저 내가 쓰는 AI를 고릅니다. 고른 AI에 맞는 순서만 보입니다.</p><div class="aisel" role="group" aria-label="내가 쓰는 AI"><span>내가 쓰는 AI</span><button type="button" data-ai="claude">클로드</button><button type="button" data-ai="gpt">챗GPT</button></div></header><div class="aisel float" role="group" aria-label="내가 쓰는 AI"><span>내가 쓰는 AI</span><button type="button" data-ai="claude">클로드</button><button type="button" data-ai="gpt">챗GPT</button></div>'
        if EXTRA else
        '<header class="hero"><h1>이틀 뒤, 내 손에<br>My Career Dashboard</h1>\n<p>강사 화면을 보고 따라 하다가 놓치면 이 가이드에서 같은 단계를 찾아 이어 갑니다. 사진을 누르면 크게 보입니다.</p></header>')

page = f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>노션으로 완성하는 취업 준비 시스템 · 따라 하기 가이드</title><style>{CSS}</style></head>
<body>
<div class="bar" role="status"><span class="dot"></span><span>접속 <b id="cnt">0</b>명</span>
<div class="now"><span id="nowtxt"></span><div class="meter"><i id="fill"></i></div></div>
<span class="me" id="me"></span><button type="button" id="open">전체 현황</button></div>
<div class="wrap">
<nav aria-label="교시 목록"><h1>노션으로 완성하는<br>취업 준비 시스템</h1><p class="sub">{SUB}</p><div class="links">{''.join(nav)}</div></nav>
<main>
{HERO}
{INTRO}
{''.join(section(s) for s in S)}
{BANK_HTML}
</main></div>
<dialog id="zoom" aria-label="사진 크게 보기"><img alt=""></dialog>
<dialog id="login" class="box"><form id="form"><h2>수업 들어가기</h2><p>닉네임과 숫자 4자리를 정해 주시기 바랍니다. 다른 기기에서 같은 값으로 들어오면 체크한 내용이 이어집니다. 닉네임은 모두에게 보입니다.</p>
<label for="nick">닉네임</label><input id="nick" maxlength="12" autocomplete="off" required>
<label for="pin">비밀번호 (숫자 4자리)</label><input id="pin" type="password" inputmode="numeric" maxlength="4" autocomplete="off" required>
<p class="err" id="err" role="alert"></p><button class="go">들어가기</button></form></dialog>
<dialog id="board" class="box board"><div class="top"><h2>전체 현황</h2><span id="sum"></span><span><button type="button" class="x" id="out">닉네임 바꾸기</button> <button type="button" class="x" id="close">닫기</button></span></div>
<div id="grid"></div></dialog>
<script>const API={json.dumps(API_URL)},KEY={json.dumps(API_KEY)},LESSONS={json.dumps(LESSONS, ensure_ascii=False)};{JS}</script></body></html>"""

with open(os.path.join(HERE, "preview.html" if EXTRA else "index.html"), "w", encoding="utf-8") as f: f.write(page)
print("steps", sum(len(s["steps"]) for s in S), "missing", missing)
