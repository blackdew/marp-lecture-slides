# -*- coding: utf-8 -*-
"""실습지와 진행표를 만드는 공통 부품. 주차별 _build/handouts.py 가 불러 씁니다.

    import _shared
    from handkit import *          # 덱에서 읽는 함수와 문서 틀
    from handkit import _h         # 밑줄로 시작하는 이름은 따로 불러옵니다

주차 번호는 명령의 첫 인자에서 읽습니다 (python3 handouts.py 3). 덱은 그 주차의 wN.py 입니다.
프롬프트 문장, 표, 시각은 덱에서 읽어 옵니다. 보내는 문장 전체는 wN.SAY 에 있고,
화면의 줄과 같은 내용인지 여기서 검사합니다.
"""
import html as _h
import importlib
import pathlib
import re
import sys

from deck import page                               # noqa: F401  (import 순서 고정)

n = sys.argv[1]
m = importlib.import_module('w' + n)
out = pathlib.Path(m.__file__).resolve().parent.parent
SUBJECT = re.sub(r'^\d+주차\s*', '', m.TITLE)


# ───────────────────────── 덱에서 읽기 ─────────────────────────
def _text(h):
    return _h.unescape(re.sub(r'<[^>]+>', '', h.replace('<br>', ' '))).strip()


def _body(sec):
    """발표자 노트를 뺀 장표 HTML."""
    return re.sub(r'<div class="note">.*?</div>\s*(?=</section>)', '', sec, flags=re.S)


SLIDES = []                                         # (제목, 구간, 시각(분) 또는 None, 화면 문장, 원본 HTML)
for sec in m.S:
    title = re.search(r'data-title="([^"]*)"', sec).group(1)
    part = _h.unescape(re.search(r'data-part="([^"]*)"', sec).group(1))
    tm = re.search(r'(\d\d):(\d\d)', part)
    mins = int(tm.group(1)) * 60 + int(tm.group(2)) if tm else None
    seg = re.sub(r'\s*·?\s*\d\d:\d\d.*$', '', part).replace('BREAK', '쉬는 시간')
    body = _body(sec)
    line = re.search(r'<p class="(?:quipline|shotline)">(.*?)</p>|<h2 class="a">(.*?)</h2>|<h1>(.*?)</h1>',
                     body, flags=re.S)
    SLIDES.append((title, seg, mins, _text(next(g for g in line.groups() if g)) if line else '', sec))


def slide(title):
    hit = [s for s in SLIDES if s[0] == title]
    assert len(hit) == 1, '장표를 찾지 못했습니다: %s (%d개)' % (title, len(hit))
    return hit[0]


def prompt(title):
    """장표 화면에 따옴표로 적힌 프롬프트 한 개."""
    line = slide(title)[3]
    assert line.startswith('“') and line.endswith('”'), '프롬프트 장표가 아닙니다: ' + title
    return line[1:-1]


def clock(title):
    return '%02d:%02d' % divmod(slide(title)[2], 60)


def lines_of(title):
    """lines() 부품의 (라벨, 문장) 목록."""
    rows = re.findall(r'<div><b>(.*?)</b><span>(.*?)</span></div>', _body(slide(title)[4]))
    assert rows, 'lines 가 없습니다: ' + title
    return [(_text(a), _text(b).strip('“”')) for a, b in rows]


def table_of(title):
    rows = re.findall(r'<tr>(.*?)</tr>', _body(slide(title)[4]), flags=re.S)
    return [[_text(c) for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', r, flags=re.S)] for r in rows]


def cue(title, name):
    """발표자 노트에서 머리말이 name 인 문단."""
    hit = re.search(r'<span class="cue">' + re.escape(name) + r'</span> (.*?)</p>', slide(title)[4], flags=re.S)
    assert hit, '노트 머리말이 없습니다: %s / %s' % (title, name)
    return _text(hit.group(1))


def quotes_of(title):
    """lines() 부품에서 따옴표로 적힌 줄만. 화면에 나눠 적은 요청 문장입니다."""
    rows = re.findall(r'<div><b>(.*?)</b><span>(.*?)</span></div>', _body(slide(title)[4]))
    return [_text(b)[1:-1] for _, b in rows if _text(b).startswith('“') and _text(b).endswith('”')]


def _norm(s):
    return re.sub(r'[\s.,]', '', s)


SAY = {}                                            # 장표 제목 → 보내는 문장 목록
for _t, _v in m.SAY.items():
    SAY[_t] = [_v] if isinstance(_v, str) else list(_v)
    assert _norm(''.join(SAY[_t])) == _norm(''.join(quotes_of(_t))), '화면의 줄과 보내는 문장이 다릅니다: ' + _t


def one(title):
    assert len(SAY[title]) == 1, title
    return SAY[title][0]


def tool(title):
    """요청 장표의 '쓰는 도구' 줄."""
    return '<p class="note">에이전트가 쓰는 도구: <b>' + _h.escape(dict(lines_of(title))['쓰는 도구']) + '</b></p>'


def warn(text):
    return '<p class="warn">' + text + '</p>'


def learned(title):
    """'익힌 방법' 장표의 방법과 내 일에 쓰는 예."""
    d = dict(lines_of(title))
    return ('<p class="got">익힌 방법: <b>' + _h.escape(d['방법']) + '</b><br>활용할 곳: '
            + _h.escape(d['활용할 곳']) + '</p>')


# ───────────────────────── 공통 틀 ─────────────────────────
CSS = """
:root{--bg:#F6F5F2;--panel:#fff;--line:#DEDAD1;--fg:#1A1D22;--dim:#525B66;--faint:#88919C;
  --acc:#13735F;--accs:rgba(19,115,95,.09)}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--fg);line-height:1.6;font-size:16px;word-break:keep-all;
  font-family:"IBM Plex Sans KR","Noto Sans KR",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
main{max-width:820px;margin:0 auto;padding:28px 16px 56px}
header{margin-bottom:20px}
.kicker{font-size:12px;letter-spacing:.16em;color:var(--acc);font-weight:600}
h1{font-size:28px;line-height:1.3;margin:6px 0 4px}
.lede{color:var(--dim);margin:0}
section{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px 20px;margin:14px 0;
  break-inside:avoid}
h2{font-size:19px;margin:0 0 10px;line-height:1.4}
h2 small{font-size:13px;font-weight:500;color:var(--faint);margin-left:8px}
h3{font-size:15px;margin:16px 0 6px;color:var(--dim)}
p{margin:6px 0}
ul,ol{margin:6px 0;padding-left:22px}
li{margin:3px 0}
.q{display:block;background:var(--accs);border-left:3px solid var(--acc);border-radius:6px;
  padding:9px 12px;margin:8px 0;font-weight:600}
.say{font-weight:600;color:var(--acc)}
td .say{white-space:nowrap}
.tw{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:15px}
th,td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
th{background:#F1EEE8;font-weight:600;white-space:nowrap}
td.w{min-width:180px;padding:4px 6px}
textarea.f{display:block;width:100%;min-height:36px;border:1.5px solid var(--line);border-radius:6px;
  background:#fff;color:inherit;font:inherit;font-size:16px;line-height:1.5;padding:5px 2px;
  resize:none;overflow:hidden}
td.w textarea.f{border:0}
textarea.f::placeholder{color:var(--dim);opacity:.8}
textarea.f:focus-visible{outline:2px solid var(--acc);outline-offset:1px}
.blank{margin:4px 0 10px}
.pick{display:flex;flex-wrap:wrap;gap:8px 18px;margin:8px 0;padding:0;list-style:none}
.pick li{margin:0}
.pick label{display:inline-flex;align-items:center;gap:7px;cursor:pointer}
.pick input{width:17px;height:17px;margin:0;accent-color:var(--acc)}
.store{display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px;margin:12px 0 0;font-size:14px;color:var(--dim)}
.store button{font:inherit;font-size:13px;color:var(--dim);background:var(--panel);border:1px solid var(--line);
  border-radius:8px;padding:5px 11px;cursor:pointer}
.store button:focus-visible{outline:2px solid var(--acc);outline-offset:1px}
.store button.arm{color:#fff;background:#B3261E;border-color:#B3261E}
#save-status{color:var(--acc);font-weight:600}
.tag{display:inline-block;font-size:12px;font-weight:600;color:var(--acc);background:var(--accs);
  border-radius:99px;padding:1px 9px;margin-left:6px;white-space:nowrap}
.note{font-size:14px;color:var(--dim)}
.warn{background:#FBEDEC;border-left:3px solid #B3261E;border-radius:6px;padding:9px 12px;margin:8px 0;font-weight:600}
.got{background:var(--accs);border-radius:6px;padding:8px 12px;margin:12px 0 0}
tr.do td{background:var(--accs)}
td.t{white-space:nowrap;font-variant-numeric:tabular-nums}
footer{font-size:13px;color:var(--faint);margin-top:18px}
@media (max-width:560px){h1{font-size:23px}section{padding:15px 14px}table{font-size:14px}}
@media print{
  @page{size:A4;margin:14mm}
  body{background:#fff;font-size:11.5pt}
  main{max-width:none;padding:0}
  section{border-color:#bbb;margin:9px 0;padding:12px 14px}
  .q,tr.do td,th,.tag{-webkit-print-color-adjust:exact;print-color-adjust:exact}
  a{color:inherit;text-decoration:none}
  .store{display:none}
  textarea.f{border-bottom-color:#999}
  textarea.f::placeholder{color:transparent}
}
"""


def doc(title, kicker, lede, body, robots=False, top='', script='', foot=True):
    return ('<!DOCTYPE html>\n<html lang="ko">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            + ('<meta name="robots" content="noindex">\n' if robots else '')
            + '<title>' + _h.escape(title) + '</title>\n<style>' + CSS + '</style>\n</head>\n<body>\n<main>\n'
            '<header><div class="kicker">' + kicker + '</div><h1>' + _h.escape(title) + '</h1>'
            '<p class="lede">' + lede + '</p>' + top + '</header>\n' + body +
            ('\n<footer>이 문서는 <code>_build/handouts.py</code>가 덱에서 만든 생성물입니다.</footer>\n' if foot else '\n') +
            '</main>\n' + (('<script>' + script + '</script>\n') if script else '') + '</body>\n</html>\n')


def q(text):
    return '<span class="q">“' + _h.escape(text) + '”</span>'


def say(text):
    return '<span class="say">“' + _h.escape(text) + '”</span>'


def sec(head, body, small='', id=''):
    """절 하나. id 를 주면 덱의 링크가 이 절로 바로 옵니다 (wN.py 의 ws)."""
    return ('<section' + ((' id="' + id + '"') if id else '') + '><h2>' + head
            + (('<small>' + small + '</small>') if small else '') + '</h2>' + body + '</section>')


def tbl(headers, rows, cls=None):
    o = ['<div class="tw"><table><thead><tr>' + ''.join('<th>' + h + '</th>' for h in headers) + '</tr></thead><tbody>']
    for i, r in enumerate(rows):
        o.append('<tr' + ((' class="' + cls[i] + '"') if cls and cls[i] else '') + '>' + ''.join(r) + '</tr>')
    o.append('</tbody></table></div>')
    return ''.join(o)


def td(text, c=None):
    return '<td' + ((' class="' + c + '"') if c else '') + '>' + text + '</td>'


# 입력 칸마다 고정된 이름(key)을 붙입니다. 저장한 값은 이 이름으로 되찾으므로,
# 칸을 추가하거나 순서를 바꿔도 이미 적어 둔 값이 다른 칸으로 밀리지 않습니다.
def field(key, label, rows=1, ph='여기에 입력'):
    return ('<textarea class="f" data-k="%s" rows="%d" aria-label="%s" placeholder="%s"></textarea>'
            % (key, rows, _h.escape(label, quote=True), _h.escape(ph, quote=True)))


def cell(key, label, ph='여기에 입력'):
    return '<td class="w">' + field(key, label, ph=ph) + '</td>'


def blank(key, label, ph='여기에 입력'):
    return '<div class="blank">' + field(key, label, 2, ph) + '</div>'


def choose(key, label, items, kind='radio'):
    """선택 칸. radio 는 하나만 고르고, checkbox 는 항목마다 따로 저장합니다."""
    o = ['<ul class="pick"' + (' role="radiogroup"' if kind == 'radio' else '')
         + ' aria-label="' + _h.escape(label, quote=True) + '">']
    for i, text in enumerate(items):
        attrs = ('type="radio" name="%s" data-k="%s" value="%s"' % (key, key, _h.escape(text, quote=True))
                 if kind == 'radio' else 'type="checkbox" data-k="%s-%d"' % (key, i + 1))
        o.append('<li><label><input ' + attrs + '>' + _h.escape(text) + '</label></li>')
    o.append('</ul>')
    return ''.join(o)


STORE_NOTE = ('<p class="store"><span>적은 내용은 이 기기의 브라우저에 저장됩니다. '
              '다른 기기나 다른 브라우저에서는 보이지 않습니다.</span>'
              '<button type="button" id="clear-all">적은 내용 모두 지우기</button>'
              '<span id="save-status" role="status" aria-live="polite"></span></p>')

# 저장소를 쓸 수 없는 브라우저(사생활 보호 모드 등)에서도 입력은 되도록 모든 접근을 try 로 감쌉니다.
_STORE_JS = r"""
(function () {
  var KEY = '__STORE_KEY__';
  var data = {};
  var status = document.getElementById('save-status');
  var timer = null;
  function tell(text) {
    status.textContent = text;
    clearTimeout(timer);
    timer = setTimeout(function () { status.textContent = ''; }, 2500);
  }
  try { data = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; }
  catch (e) { data = {}; }
  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(data)); tell('저장했습니다'); }
    catch (e) { tell('이 브라우저에서는 저장할 수 없습니다. 창을 닫으면 내용이 사라집니다.'); }
  }
  function grow(el) { el.style.height = 'auto'; el.style.height = el.scrollHeight + 'px'; }
  var texts = document.querySelectorAll('textarea[data-k]');
  var picks = document.querySelectorAll('input[data-k]');
  function fill() {
    texts.forEach(function (el) {
      el.value = typeof data[el.dataset.k] === 'string' ? data[el.dataset.k] : '';
      grow(el);
    });
    picks.forEach(function (el) {
      el.checked = el.type === 'radio' ? data[el.dataset.k] === el.value : data[el.dataset.k] === true;
    });
  }
  texts.forEach(function (el) {
    el.addEventListener('input', function () { data[el.dataset.k] = el.value; grow(el); save(); });
  });
  picks.forEach(function (el) {
    el.addEventListener('change', function () {
      data[el.dataset.k] = el.type === 'radio' ? el.value : el.checked;
      save();
    });
  });
  fill();
  window.addEventListener('resize', function () { texts.forEach(grow); });
  window.addEventListener('beforeprint', function () { texts.forEach(grow); });

  // 지우기는 두 번 눌러야 실행됩니다. 실수로 한 번 누른 경우에는 4초 뒤에 원래대로 돌아갑니다.
  var clear = document.getElementById('clear-all');
  var label = clear.textContent;
  var armed = null;
  clear.addEventListener('click', function () {
    if (!armed) {
      clear.classList.add('arm');
      clear.textContent = '한 번 더 누르면 모두 지워집니다';
      armed = setTimeout(function () { armed = null; clear.classList.remove('arm'); clear.textContent = label; }, 4000);
      return;
    }
    clearTimeout(armed); armed = null;
    clear.classList.remove('arm'); clear.textContent = label;
    data = {};
    try { localStorage.removeItem(KEY); } catch (e) {}
    fill();
    tell('모두 지웠습니다');
  });
})();
"""


def timetable(do, show, ask, end=120):
    """시각별 진행표. do 는 수강생이 직접 하는 장표, show 는 강사가 보여 주는 장표, ask 는 채팅창으로 답을 듣는 장표."""
    timed = [s for s in SLIDES if s[2] is not None]
    rows, cls = [], []
    for i, (title, seg, mins, line, _) in enumerate(timed):
        nxt = timed[i + 1][2] if i + 1 < len(timed) else end
        tag = ('<span class="tag">실습</span>' if title in do else
               '<span class="tag">시연</span>' if title in show else
               '<span class="tag">질문</span>' if title in ask else '')
        rows.append([td('%02d:%02d' % divmod(mins, 60), 't'), td('%d분' % (nxt - mins), 't'),
                     td(_h.escape(re.sub(r'^\d+주차 · ', '', seg))), td(_h.escape(title) + tag),
                     td(_h.escape(line))])
        cls.append('do' if title in do else None)
    return tbl(['시각', '시간', '구간', '장표', '화면의 글'], rows, cls)


def store_js(key):
    """실습지의 입력을 브라우저에 저장하는 스크립트. key 는 강의마다 다른 저장 이름입니다."""
    return _STORE_JS.replace('__STORE_KEY__', key)


def write(pages):
    """pages = [(파일 이름, 문서를 돌려주는 함수), ...]"""
    for name, fn in pages:
        text = fn()
        (out / name).write_text(text, encoding='utf-8')
        print('%-15s %6d bytes' % (name, len(text.encode())))
