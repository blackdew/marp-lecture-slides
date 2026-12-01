# -*- coding: utf-8 -*-
"""3주차 화면 캡처. ../captures/ 의 파일을 덱에 넣을 수 있는 data URI 로 읽습니다.

캡처를 바꾸려면 captures/ 의 파일만 교체합니다. 덱 생성기는 이 data URI 를 다시 ../images/ 의 파일로 저장합니다.
"""
import base64
import pathlib

_CAP = pathlib.Path(__file__).resolve().parent.parent / 'captures'


def _uri(name):
    return 'data:image/jpeg;base64,' + base64.b64encode((_CAP / name).read_bytes()).decode()


# 2026-12-01, 앱에 들어 있는 Codex 실행 파일에 실제로 요청해서 받은 결과
GUIDE = _uri('folder-guide.jpg')        # 에이전트가 쓴 ‘폴더 안내.txt’의 앞부분. 글을 화면에 옮겨서 찍음
ONEPAGE = _uri('folder-onepage.jpg')    # 에이전트가 만든 한 장짜리 설명 자료 ‘폴더 한눈에.html’
