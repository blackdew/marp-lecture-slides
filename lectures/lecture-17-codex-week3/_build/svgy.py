# -*- coding: utf-8 -*-
"""3주차 픽토그램. 1주차 svgw.py 와 같은 방식(120x120, currentColor 선)으로 그립니다.

글자는 물음표처럼 기호 하나만 넣습니다. 설명은 장표의 문장과 발표자 노트에 둡니다.
2주차의 픽토그램(svgx.py)도 함께 씁니다. 여기에는 3주차에서 새로 필요한 것만 둡니다.
"""
from svgw import _s

_FOLDER = '<path d="M12 36a8 8 0 0 1 8-8h24l10 10h46a8 8 0 0 1 8 8v44a8 8 0 0 1-8 8H20a8 8 0 0 1-8-8z"/>'

FOLDERQ = _s("물음표가 든 폴더", _FOLDER + """
<text x="60" y="86" text-anchor="middle" font-size="40" font-weight="700" fill="currentColor" stroke="none">?</text>""")

PILE = _s("빠르게 쌓이는 문서", """
<rect x="14" y="40" width="50" height="64" rx="6" opacity=".35"/>
<rect x="30" y="26" width="50" height="64" rx="6" opacity=".6"/>
<rect x="46" y="12" width="50" height="64" rx="6"/>
<path d="M58 30h26M58 42h26M58 54h16" opacity=".55"/>
<path d="M100 88h14M107 81v14" stroke-width="4"/>""")

SPEAK = _s("문서를 보여 주며 설명하는 사람", """
<circle cx="28" cy="42" r="11"/><path d="M8 96V84a20 20 0 0 1 40 0v12"/>
<rect x="68" y="20" width="42" height="58" rx="6"/>
<path d="M78 36h22M78 48h22M78 60h14" opacity=".55"/>
<path d="M48 58h14" stroke-width="5"/>""")

SHRINK = _s("긴 문서를 짧게 줄인 모습", """
<rect x="10" y="8" width="40" height="104" rx="6" opacity=".5"/>
<path d="M20 24h20M20 36h20M20 48h20M20 60h20M20 72h20M20 84h20M20 96h12" opacity=".4"/>
<path d="M56 60h12m-5-6l6 6-6 6"/>
<rect x="74" y="34" width="38" height="52" rx="6"/>
<path d="M83 48h20M83 60h20M83 72h12" stroke-width="4"/>""")

MATCH = _s("문서와 폴더를 서로 대조하는 모습", """
<rect x="8" y="24" width="38" height="72" rx="6"/>
<path d="M17 42h20M17 54h20M17 66h20M17 78h12" opacity=".55"/>
<path d="M52 52h16m-5-5l5 5-5 5M68 68H52m5-5l-5 5 5 5"/>
<path d="M74 44a6 6 0 0 1 6-6h10l6 6h12a6 6 0 0 1 6 6v32a6 6 0 0 1-6 6H80a6 6 0 0 1-6-6z"/>""")

CHATDOC = _s("흐려지는 말풍선과 남아 있는 문서", """
<path d="M10 20h44a8 8 0 0 1 8 8v24a8 8 0 0 1-8 8H38L26 72V60H10a8 8 0 0 1-8-8V28a8 8 0 0 1 8-8z"
 transform="translate(6 4)" stroke-dasharray="5 6" opacity=".45"/>
<rect x="66" y="34" width="44" height="72" rx="6"/>
<path d="M76 52h24M76 64h24M76 76h24M76 88h14" opacity=".55"/>""")
