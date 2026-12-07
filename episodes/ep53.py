"""53편 - 방문 열고 자면, 불날 때 위험해요 (열린 방 500도 넘음 / 닫힌 방 38도 아래)
주제 아레나 2026-12-07 (100개, 10관점 서브에이전트) — 1차 탈락 29개(관점끼리 겹침 28: 소화기 게이지 ×6·멀티탭 ×5·
경량칸막이 ×3·가스불 색 ×4·가습기 ×4 등 + 이미 만든 편 1: 굴 노로 = 47편) → 71강.
결승: '방문 닫고 자기'(미스터리, 5·5·4·5 = 19) vs '소화기 바늘 초록이어도 못 씀'(미스터리, 4·4·5·5... 19)
→ 동률, ARENA 규칙대로 의외성 우선 → 방문 닫고 자기 우승.
사실:
- 화재 확산 중 문을 닫은 방은 평균 100°F(약 38°C) 미만, 문을 연 방은 1,000°F(약 538°C) 이상.
  일산화탄소: 연 방 약 10,000ppm, 닫은 방 약 100ppm (100배)
  — UL 화재안전연구소(FSRI) 'Close Before You Doze' https://fsri.org/programs/close-you-doze
  — Fire Engineering 2018-11-19 https://www.fireengineering.com/fire-safety/ul-fsri-close-the-door-on-fast-moving-home-fires/
- 요즘 집은 화재경보 뒤 피할 시간이 약 3분 이하 (예전 17분)
  — 같은 Fire Engineering 기사, UL 보도자료 2020-10-05
    https://ul.org/new-demonstration-video-shows-you-only-have-three-minutes-escape-home-fire
- 소방청: 집안 화재 시 현관문·방화문 닫고 대피, 대피가 어려우면 방문을 닫고 젖은 수건으로 틈을 막기
  — 서울신문 2026-04-22 https://m.seoul.co.kr/news/2026/04/22/20260422500297
그대로(지난 편과 같게): 평면 그림 · steady 목소리 · 위험형 첫 문장(H19, 계산형 숫자 없음) · 첫 화면 글자 한 덩어리 ·
단어별 팡, 강조 단어에 가장 크게(H17) · 첫 장면 가운데 열린 방문 하나(H15) · 끝 = 첫 장면(H13) · 마지막 '부모님께'(L10).
바꿀 것 1개 (플레이북 12/4 '다음 영상 방향' 1 = H18 유지): 첫 보상 줄을 3초 안에 쉬운 결과어로
("열린 방은, 오백 도가 넘거든요"), 연구소 이름은 그 뒤 줄로. 첫 문장 약속(방문 열고 잠 → 불날 때 위험) = 답의 범위(L31)."""
import math
from PIL import Image, ImageDraw
from kit import *
from vtl import build, main

BG1 = (34, 40, 70)
WALL = (58, 66, 104)
FLOOR = (44, 50, 82)
DOOR = (196, 140, 92)
DOOR_D = (150, 102, 64)
FIRE = (255, 120, 60)
HOT = (255, 90, 70)
COOL = (110, 210, 160)
SMOKE = (150, 150, 160)


def ez(k):
    k = max(0.0, min(1.0, k)); return k * k * (3 - 2 * k)


def lw(v):
    return max(2, int(v * C0[0] * SC))


def P(x, y):
    return cxy(C0, x, y)


def room(d, im, r, opened=1.0, smoke=0.0, glow=0.0, sleeper=True, s=1.0, cx=540):
    """Bedroom: wall, floor, door on the left (opened 0..1), bed with a sleeper on the right.
    glow = orange fire light in the hallway behind the door; smoke = grey puffs coming through the doorway."""
    ox = cx - 540
    X = lambda x: ox + 540 + (x - 540) * s
    Y = lambda y: 760 + (y - 760) * s
    rr(d, C0, X(110), Y(400), X(970), Y(1130), 30 * s, fill=WALL + (255,))
    d.rectangle([P(X(110), Y(1010)), P(X(970), Y(1130))], fill=FLOOR + (255,))
    # doorway (hallway behind)
    hall = tuple(int(a + (b - a) * glow) for a, b in zip((24, 26, 40), (150, 60, 30)))
    d.rectangle([P(X(170), Y(520)), P(X(430), Y(1010))], fill=hall + (255,))
    if glow > 0:
        for i in range(4):
            fx = X(210 + i * 65); fy = Y(1010)
            h = (70 + 40 * math.sin(r * 9 + i * 1.7)) * s * glow
            d.polygon([P(fx - 30 * s, fy), P(fx, fy - h), P(fx + 30 * s, fy)], fill=FIRE + (255,))
    # door leaf: closed = fills doorway, open = swung toward viewer (narrow trapezoid at hinge side)
    w = 260 * (1 - 0.82 * opened)
    d.polygon([P(X(170), Y(520)), P(X(170 + w), Y(520 - 40 * opened)), P(X(170 + w), Y(1010 + 40 * opened)), P(X(170), Y(1010))],
              fill=DOOR + (255,), outline=DOOR_D + (255,))
    if opened < 0.5:
        circ(d, C0, X(170 + w - 34), Y(770), 13 * s, fill=(240, 210, 120, 255))
    d.rectangle([P(X(160), Y(510)), P(X(440), Y(522))], fill=DOOR_D + (255,))
    # bed
    rr(d, C0, X(560), Y(860), X(940), Y(1000), 24 * s, fill=(236, 238, 246, 255))
    rr(d, C0, X(560), Y(840), X(660), Y(900), 20 * s, fill=(255, 255, 255, 255))
    rr(d, C0, X(640), Y(870), X(940), Y(980), 22 * s, fill=(120, 150, 230, 255))
    d.rectangle([P(X(570), Y(995)), P(X(600), Y(1040))], fill=(160, 120, 90, 255))
    d.rectangle([P(X(900), Y(995)), P(X(930), Y(1040))], fill=(160, 120, 90, 255))
    if sleeper:
        emo(im, X(612), Y(815), 110 * s, "😴")
    if smoke > 0:
        for i in range(9):
            ph = (r * 0.5 + i / 9.0) % 1.0
            sx = X(380 + 520 * ph * smoke + 30 * math.sin(i * 2.1))
            sy = Y(620 - 120 * ph + 40 * math.sin(r * 2 + i))
            rad = (40 + 70 * ph) * s
            circ(d, C0, sx, sy, rad, fill=SMOKE + (int(150 * smoke * (1 - ph * 0.6)),))


def thermo(d, cx, cy, lev, col, s=1.0):
    rr(d, C0, cx - 34 * s, cy - 300 * s, cx + 34 * s, cy + 160 * s, 34 * s, fill=(250, 250, 252, 255))
    circ(d, C0, cx, cy + 190 * s, 70 * s, fill=col + (255,))
    top = cy + 160 * s - 440 * s * lev
    rr(d, C0, cx - 18 * s, top, cx + 18 * s, cy + 170 * s, 18 * s, fill=col + (255,))


# ---------------- scenes ----------------
def sHook(r, im, d):  # 0 s: open bedroom door at night, slow zoom; smoke starts creeping in (danger, answer hidden)
    panel(d, BG1)
    z = 1.0 + 0.10 * ez(r / 3.0)
    room(d, im, r, opened=1.0, smoke=min(1.0, 0.25 + r * 0.35), glow=min(1.0, 0.2 + r * 0.4), s=0.95 * z)
    if r > 1.2:
        emo(im, 300, 450, 110 * kpop(r, 1.2, .3) + 5 * math.sin(r * 8), "🔥")


def sOpen500(r, im, d):  # 열린 방은, 오백 도가 넘거든요 (첫 보상, 쉬운 결과어)
    panel(d, (60, 36, 50))
    room(d, im, r + 3, opened=1.0, smoke=1.0, glow=1.0, sleeper=False, s=0.78, cx=430)
    lev = 0.2 + 0.75 * ez((r - 0.1) / 0.9)
    thermo(d, 880, 760, lev, HOT, 0.85)
    if r > 0.9:
        pill(d, C0, 540, 1130, "500도 넘음", 70, HOT, WHITE, sc=kpop(r, 0.9, .35))
    pill(d, C0, 430, 420, "문 열린 방", 52, WHITE, INK, sc=kpop(r, 0.05))


def sClosed38(r, im, d):  # 그런데 문만 닫혀 있으면? 서른여덟 도 아래예요
    panel(d, BG1)
    op = 1.0 - ez((r - 0.1) / 0.7)
    room(d, im, r, opened=op, smoke=0.6 * op, glow=0.8, sleeper=True, s=0.78, cx=430)
    lev = 0.2 + 0.18 * ez((r - 0.8) / 0.6)
    thermo(d, 880, 760, lev, COOL, 0.85)
    pill(d, C0, 430, 420, "문 닫힌 방", 52, WHITE, INK, sc=kpop(r, 0.05))
    if r > 1.2:
        pill(d, C0, 540, 1130, "38도 아래", 70, COOL, INK, sc=kpop(r, 1.2, .35))
    if r > 2.2:
        emo(im, 880, 420, 110 * kpop(r, 2.2, .3), "😌")


def sLab(r, im, d):  # 미국 화재안전연구소가, 집에 실제로 불을 내서 실험했어요
    panel(d, (40, 50, 84))
    # two-room house cross-section: left room door open (red), right room door closed (green)
    P_ = lambda x, y: P(x, y)
    d.polygon([P_(170, 560), P_(540, 400), P_(910, 560)], fill=(120, 80, 70, 255))
    rr(d, C0, 190, 560, 890, 1040, 10, fill=(230, 232, 240, 255))
    d.rectangle([P_(535, 560), P_(545, 1040)], fill=(120, 124, 140, 255))
    rr(d, C0, 230, 640, 500, 1000, 8, fill=(255, 170, 120, 255))
    rr(d, C0, 580, 640, 850, 1000, 8, fill=(200, 236, 216, 255))
    for i in range(3):
        fx = 290 + i * 80; h = 80 + 30 * math.sin(r * 9 + i)
        d.polygon([P_(fx - 30, 1000), P_(fx, 1000 - h), P_(fx + 30, 1000)], fill=FIRE + (255,))
    d.rectangle([P_(500, 820), P_(512, 1000)], fill=DOOR + (255,))       # open door edge
    d.rectangle([P_(560, 820), P_(585, 1000)], fill=DOOR_D + (255,))     # closed door
    k = kpop(r, 0.6, .3)
    if k > 0:
        badge(d, C0, 365, 600, 34 * k, RED, "x", min(1.0, k))
        badge(d, C0, 715, 600, 34 * k, GREEN, "check", min(1.0, k))
    emo(im, 870, 430, 120 * kpop(r, 0.1, .3), "🔬")
    if r > 1.1:
        pill(d, C0, 540, 1130, "미국 화재안전연구소 실험", 50, YEL, INK, sc=kpop(r, 1.1))
    if r > 2.3:
        pill(d, C0, 365, 520, "열림", 44, HOT, WHITE, sc=kpop(r, 2.3))
        pill(d, C0, 715, 520, "닫힘", 44, COOL, INK, sc=kpop(r, 2.5))


def sCO(r, im, d):  # 독한 일산화탄소도, 백 배나 차이 났어요
    panel(d, (46, 40, 76))
    base = 1040
    k1 = ez((r - 0.1) / 0.8)
    rr(d, C0, 260, base - 560 * k1, 460, base, 16, fill=HOT + (255,))
    rr(d, C0, 620, base - 12, 820, base, 6, fill=COOL + (255,))
    k2 = ez((r - 0.6) / 0.3)
    if k2 > 0:
        rr(d, C0, 620, base - 18 * k2, 820, base, 6, fill=COOL + (255,))
    txt(d, C0, 360, base + 50, "문 열림", 40, WHITE)
    txt(d, C0, 720, base + 50, "문 닫힘", 40, WHITE)
    if r > 0.9:
        txt(d, C0, 360, base - 600, "10,000", 46, WHITE)
        txt(d, C0, 720, base - 70, "100", 46, WHITE)
    emo(im, 540, 420, 100 * kpop(r, 0.05, .3), "☠️")
    if r > 1.4:
        pill(d, C0, 720, 700, "100배 차이", 64, YEL, INK, sc=kpop(r, 1.4, .35))


def sThree(r, im, d):  # 요즘 집은 불이 빨라서, 피할 시간이 삼 분도 안 될 수 있어요
    panel(d, BG1)
    cx, cy, R = 540, 740, 250
    circ(d, C0, cx, cy, R + 24, fill=(250, 250, 252, 255))
    circ(d, C0, cx, cy, R, fill=(255, 236, 230, 255))
    frac = 1.0 - min(1.0, max(0.0, r - 0.2) / 3.6)
    pts = [P(cx, cy)] + [P(cx + R * math.sin(2 * math.pi * frac * j / 40), cy - R * math.cos(2 * math.pi * frac * j / 40)) for j in range(41)]
    if frac > 0.01:
        d.polygon(pts, fill=HOT + (255,))
    secs = int(180 * frac)
    pill(d, C0, cx, cy, f"{secs // 60}:{secs % 60:02d}", 84, INK, WHITE)
    if r > 0.8:
        pill(d, C0, 540, 1130, "피할 시간 3분 남짓", 58, YEL, INK, sc=kpop(r, 0.8))


def sCloseNight(r, im, d):  # 그러니 잘 때는, 방문을 꼭 닫으세요
    panel(d, (40, 50, 84))
    op = 1.0 - ez((r - 0.2) / 0.8)
    room(d, im, r, opened=op, smoke=0.0, glow=0.0, sleeper=True, s=0.95)
    emo(im, 330 + 120 * (1 - op), 760, 120, "✋")
    if r > 1.0:
        badge(d, C0, 300, 470, 46 * kpop(r, 1.0, .3), GREEN, "check", 1.0)
        pill(d, C0, 540, 1150, "잘 때 방문 닫기", 62, YEL, INK, sc=kpop(r, 1.0))


def sFrontDoor(r, im, d):  # 불이 나서 나갈 때도, 현관문은 닫고 나오세요
    panel(d, BG1)
    rr(d, C0, 200, 430, 880, 1080, 20, fill=(70, 78, 116, 255))
    op = 1.0 - ez((r - 0.6) / 0.8)
    d.rectangle([P(330, 500), P(630, 1060)], fill=(150, 60, 30, 255))
    for i in range(3):
        fx = 380 + i * 90; h = 90 + 30 * math.sin(r * 9 + i)
        d.polygon([P(fx - 30, 1060), P(fx, 1060 - h), P(fx + 30, 1060)], fill=FIRE + (255,))
    w = 300 * (1 - 0.85 * op)
    d.polygon([P(630, 500), P(630 - w, 500 - 30 * op), P(630 - w, 1060 + 30 * op), P(630, 1060)], fill=(120, 130, 150, 255), outline=(80, 86, 104, 255))
    emo(im, 790 + 30 * ez(r / 1.2), 800, 170, "🏃")
    txt(d, C0, 480, 470, "현관", 40, WHITE)
    if r > 1.3:
        pill(d, C0, 540, 1150, "나갈 때 현관문 닫기", 58, YEL, INK, sc=kpop(r, 1.3))


def sShare(r, im, d):  # 오늘 밤, 부모님께 꼭 보내 드리세요
    panel(d, (46, 40, 76))
    emo(im, 380, 760, 220 * kpop(r, 0.1, .3), "👵")
    emo(im, 700, 760, 220 * kpop(r, 0.3, .3), "👴")
    if r > 0.8:
        emo(im, 860, 450, 140 * kpop(r, 0.8, .3), "📲")
        rings(d, C0, 860, 450, 70, r - 0.8, col=YEL, spread=40)
    if r > 1.2:
        pill(d, C0, 540, 1060, "부모님께 보내기", 60, YEL, INK, sc=kpop(r, 1.2))


def sEnd(r, im, d):  # 루프: 첫 장면과 같은 열린 방문
    panel(d, BG1)
    room(d, im, r, opened=1.0, smoke=0.25, glow=0.2, s=0.95)
    emo(im, 830, 470, 110 * kpop(r, 0.6, .25), "🔔")


SPOKEN = [
    "방문 열고 자면, 불날 때 위험해요.",
    "열린 방은, 오백 도가 넘거든요.",
    "그런데 문만 닫혀 있으면? 서른여덟 도 아래예요.",
    "미국 화재안전연구소가, 집에 실제로 불을 내서 실험했어요.",
    "독한 일산화탄소도, 백 배나 차이 났어요.",
    "요즘 집은 불이 빨라서, 피할 시간이 삼 분 남짓이에요.",
    "그러니 잘 때는, 방문을 꼭 닫으세요.",
    "불이 나서 나갈 때도, 현관문은 닫고 나오세요.",
    "오늘 밤, 부모님께 꼭 보내 드리세요!",
    "팔로우하면, 매일 하나씩 알려 드릴게요.",
]
EMOTIONS = ["steady"] * 10
BREATHS = (2, 5)
LINES = [
    ("", None, None, sHook),
    ("", [("열린 방", W_), ("은", W_)], [("500도", Y_), ("가 넘거든요", W_)], sOpen500),
    ("", [("그런데 ", W_), ("문만 닫혀", Y_), (" 있으면?", W_)], [("38도", Y_), (" 아래예요", W_)], sClosed38),
    ("", [("미국 ", W_), ("화재안전연구소", Y_), ("가", W_)], [("집에 불을 내서 ", W_), ("직접 실험", Y_)], sLab),
    ("", [("독한 ", W_), ("일산화탄소", Y_), ("도", W_)], [("100배", Y_), ("나 차이 났어요", W_)], sCO),
    ("", [("요즘 집은 불이 빨라서", W_)], [("피할 시간 ", W_), ("3분", Y_), (" 남짓", W_)], sThree),
    ("", [("그러니 ", W_), ("잘 때", Y_), ("는", W_)], [("방문을 꼭 닫으세요", Y_)], sCloseNight),
    ("", [("불이 나서 나갈 때도", W_)], [("현관문", Y_), ("은 닫고 나오세요", W_)], sFrontDoor),
    ("", [("오늘 밤, ", W_), ("부모님께", Y_)], [("꼭 보내 드리세요", W_)], sShare),
    ("", [("팔로우", Y_), ("하면", W_)], [("매일 하나씩 알려 드려요", W_)], sEnd),
]
T = (("방문 열고 자면", W_), (" 불날 때 위험", Y_))
Q = [[[("방문", W_)], [("열고 자면", Y_)]], [[("불날 때", W_)], [("위험해요", Y_)]]]
EV = lambda s: [("whoosh", s[0] + 0.05), ("pop", s[0] + 0.6, 900), ("pop", s[0] + 1.2, 1100), ("thud", s[0] + 1.6, .5),
                ("pop", s[1] + 0.05, 800), ("thud", s[1] + 0.9, .6),
                ("whoosh", s[2] + 0.1), ("thud", s[2] + 0.8, .5), ("yes", s[2] + 1.25),
                ("pop", s[3] + 0.1, 900), ("pop", s[3] + 0.6, 1000), ("pop", s[3] + 1.1, 900),
                ("pop", s[4] + 0.05, 800), ("thud", s[4] + 0.9, .5), ("pop", s[4] + 1.4, 1100),
                ("whoosh", s[5] + 0.1), ("pop", s[5] + 0.8, 1000),
                ("whoosh", s[6] + 0.2), ("thud", s[6] + 0.95, .6), ("yes", s[6] + 1.0),
                ("whoosh", s[7] + 0.3), ("thud", s[7] + 1.35, .6), ("pop", s[7] + 1.3, 900),
                ("pop", s[8] + 0.1, 800), ("pop", s[8] + 0.8, 1000), ("yes", s[8] + 1.2),
                ("pop", s[9] + 0.2, 1000)]
EP = build(53, "ep53", LINES, T, Q, EV, qsize=104, qys=(1360, 1470), spoken=SPOKEN, emotions=EMOTIONS, breaths=BREATHS)
from sangsik2 import put, line_img, F, IY0, SHIFT


def _center_q(im, t):  # word-by-word pang; strongest on '열고 자면' and '위험해요' (H17)
    if t >= EP.qend:
        return
    out = 1 - ease((t - (EP.qend - 0.2)) / 0.2)
    rows, ys, size = EP.qhook
    tmp = ImageDraw.Draw(Image.new("RGBA", (4, 4))); f = F(size); idx = 0
    hits = [0.05, 0.45, 1.0, 1.4]
    strong = [0.12, 0.35, 0.12, 0.35]
    for words, cy in zip(rows, ys):
        ws = [sum(tmp.textlength(sg, font=f) for sg, _ in w) for w in words]
        sp = size * 0.34; x = 540 - (sum(ws) + sp * (len(ws) - 1)) / 2
        for w, ww in zip(words, ws):
            j = min(idx, len(hits) - 1); lt = t - hits[j]; idx += 1
            if lt >= 0:
                sc = 1 + strong[j] * (1 - ease(lt / 0.25))
                put(im, line_img(tuple(w), size), x + ww / 2, cy + EP.ptop - (IY0 + SHIFT), out * ease(lt / 0.08), sc)
            x += ww + sp


EP.center_q = _center_q
if __name__ == "__main__":
    main(EP, "e53")
