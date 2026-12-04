# -*- coding: utf-8 -*-
"""3주차 화면 캡처. ../captures/ 의 파일을 덱에 넣을 수 있는 data URI 로 읽습니다.

캡처를 바꾸려면 captures/ 의 파일만 교체합니다. 덱 생성기는 이 data URI 를 다시 ../images/ 의 파일로 저장합니다.
"""
import base64
import pathlib

_CAP = pathlib.Path(__file__).resolve().parent.parent / 'captures'


def _uri(name):
    return 'data:image/jpeg;base64,' + base64.b64encode((_CAP / name).read_bytes()).decode()


# 기사 화면의 제목 부분. 언론사, 제목, 날짜만 보이게 잘랐습니다. 본문은 싣지 않습니다
NEWS_REPORT = _uri('news-seoul.jpg')    # 서울신문 2026-05-22, 공무원 해외연수 보고서
NEWS_COURT = _uri('news-mt.jpg')        # 머니투데이 2026-05-11, 법원에 낸 허위 판례
NEWS_CONSUMER = _uri('news-sbs.jpg')    # SBS 뉴스 2026-10-22, 소비자 상담 분석

# 수업을 위해 지은 예시. ../materials/3주차/받은 메일.txt 를 메일 화면 모양으로 옮겨서 찍음
MAIL = _uri('mail-request.jpg')

# 2026-12-04, 앱에 들어 있는 Codex 실행 파일에 실제로 요청해서 받은 결과
QUOTE = _uri('quote-page.jpg')          # 에이전트가 만든 견적서(quote.html)의 위쪽과 아래쪽
DELIVERY = _uri('delivery-page.jpg')    # 에이전트가 만든 거래명세표와 납품확인서(delivery.html)
RECORD = _uri('work-record.jpg')        # 에이전트가 쓴 작업 기록(work-record.html)의 앞부분. 맞추고 줄인 뒤의 내용
REPLY = _uri('mail-reply.jpg')          # 에이전트가 쓴 ‘답장.txt’의 앞부분. 글을 화면에 옮겨서 찍음
TREND = _uri('trend-report.jpg')        # 에이전트가 쓴 동향 보고(trend-report.html)의 앞부분
