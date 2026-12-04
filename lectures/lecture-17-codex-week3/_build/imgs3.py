# -*- coding: utf-8 -*-
"""3주차 화면 캡처. ../captures/ 의 파일을 덱에 넣을 수 있는 data URI 로 읽습니다.

캡처를 바꾸려면 captures/ 의 파일만 교체합니다. 덱 생성기는 이 data URI 를 다시 ../images/ 의 파일로 저장합니다.
"""
import base64
import pathlib

_CAP = pathlib.Path(__file__).resolve().parent.parent / 'captures'


def _uri(name):
    return 'data:image/jpeg;base64,' + base64.b64encode((_CAP / name).read_bytes()).decode()


# 수업을 위해 지은 예시. ../materials/3주차/받은 메일.txt 를 메일 화면 모양으로 옮겨서 찍음
MAIL = _uri('mail-request.jpg')

# 2026-12-04, 앱에 들어 있는 Codex 실행 파일에 실제로 요청해서 받은 결과
SCHEDULE = _uri('schedule-page.jpg')    # 에이전트가 처음 만든 방제 일정표(schedule-first.html)의 세 부분
RECORD = _uri('work-record.jpg')        # 에이전트가 쓴 ‘작업 기록.txt’의 앞부분. 글을 화면에 옮겨서 찍음
REPLY = _uri('mail-reply.jpg')          # 에이전트가 쓴 ‘답장.txt’의 앞부분. 글을 화면에 옮겨서 찍음
