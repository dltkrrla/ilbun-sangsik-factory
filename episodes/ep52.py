"""52편 - 이불 빨래, 40도로 돌리면 진드기 대부분 살아남아요 (40도 세탁 → 6.5%만 죽음 / 60도 이상 → 전부 죽음)
주제 아레나 2026-12-03 (95개, 10관점 서브에이전트 — 언어 관점은 5개만 제출) 우승 '이불 털면 진드기 안 죽음'(동물, 5·4·5·5 = 19).
3단계 사실 확인에서 '햇볕·털기로는 진드기가 안 죽는다'는 공식 근거를 못 찾아(기사·업체 글뿐, 오히려 '햇볕 자외선 살균' 기사도 있음),
같은 소재(이불 진드기) 안에서 근거가 분명한 '세탁 온도'로 약속을 좁힘 (L31: 첫 문장 약속 범위 = 답의 범위).
사실:
- 60도(140°F) 이상 세탁은 집먼지진드기를 모두 죽였고, 40도(104°F) 따뜻한 물 세탁은 6.5%만 죽임
  — 연세대 박중원 교수팀, 2007 미국흉부학회(ATS) 국제학술대회 발표
  (ScienceDaily 2007-05-21 https://www.sciencedaily.com/releases/2007/05/070520183542.htm ,
   MedicalXpress https://m.medicalxpress.com/news/2007-05-hotter-allergens-laundry.html)
- 침구는 매주 최소 54.4도(130°F) 이상 뜨거운 물로 빨아 진드기를 죽이고 알레르겐을 없앤다. 뜨거운 물로 못 빠는 것은
  54.4도 넘는 건조기에 최소 15분 (Mayo Clinic News Network, 2019-05-29 / 2022-06-09 수정
  https://newsnetwork.mayoclinic.org/discussion/home-remedies-dealing-with-dust-mite-allergies)
- 하버드 헬스: 침구는 일주일에 한 번 뜨거운 물(130°F)로 빨고 뜨거운 건조기로 말린다
  (https://www.health.harvard.edu/allergies/control-dust-mites-control-allergy-symptoms)
그대로(지난 편과 같게): 평면 그림 · steady 목소리 · 결과형 손해 첫 문장(H19) · 첫 화면 글자 한 덩어리(아래 자막에 첫 문장만) ·
단어별 팡, 강조 단어에 가장 크게(H17) · 첫 장면 가운데 세탁기 하나(H15) · 끝 = 첫 장면(H13) · 마지막 '부모님께'(L10).
바꿀 것 1개 (플레이북 12/3 '다음 영상 방향' 1 = H18 유지): 첫 보상 줄을 3초 안에 쉬운 결과어로
("백 마리 중 여섯 마리만 죽거든요"), 연구·기관 이름은 그 뒤 줄로."""
import math
from PIL import Image, ImageDraw
from kit import *
from vtl import build, main

BG1 = (34, 40, 70)
WM = (236, 238, 244)       # 세탁기 몸통
WATER = (90, 170, 255)
BLANKET = (255, 200, 120)
MITE = (238, 214, 170)
DEAD = (120, 124, 140)
HOT = (255, 110, 80)


def ez(k):
    k = max(0.0, min(1.0, k)); return k * k * (3 - 2 * k)


def lw(v):
    return max(2, int(v * C0[0] * SC))


def mite(d, x, y, s=1.0, dead=False, t=0.0):
    """Tiny dust mite: oval body + 4 leg pairs; dead = grey with an X."""
    col = (200, 204, 214) if dead else MITE
    wig = 0 if dead else 3 * math.sin(t * 14 + x * 0.05 + y * 0.03)
    for i in range(4):
        yy = y - 10 * s + i * 7 * s
        d.line([cxy(C0, x - 12 * s, yy), cxy(C0, x - 22 * s, yy - 5 * s + wig)], fill=col + (255,), width=lw(2.5 * s))
        d.line([cxy(C0, x + 12 * s, yy), cxy(C0, x + 22 * s, yy - 5 * s - wig)], fill=col + (255,), width=lw(2.5 * s))
    circ(d, C0, x, y, 15 * s, fill=col + (255,))
    circ(d, C0, x, y - 16 * s, 6 * s, fill=col + (255,))
    if dead:
        d.line([cxy(C0, x - 14 * s, y - 14 * s), cxy(C0, x + 14 * s, y + 14 * s)], fill=RED + (255,), width=lw(5 * s))
        d.line([cxy(C0, x + 14 * s, y - 14 * s), cxy(C0, x - 14 * s, y + 14 * s)], fill=RED + (255,), width=lw(5 * s))


def washer(d, cx, cy, s=1.0, t=0.0, temp="40°", tcol=YEL, spin=1.0, mites=0, dead=False, water=WATER):
    """Front-loading washer: body, dial with temperature, round door with spinning blanket (+ mites inside)."""
    rr(d, C0, cx - 260 * s, cy - 320 * s, cx + 260 * s, cy + 320 * s, 36 * s, fill=WM + (255,))
    rr(d, C0, cx - 260 * s, cy - 320 * s, cx + 260 * s, cy - 200 * s, 36 * s, fill=(210, 214, 226, 255))
    circ(d, C0, cx + 160 * s, cy - 262 * s, 78 * s, fill=(60, 66, 92, 255))
    txt(d, C0, cx + 160 * s, cy - 262 * s, temp, max(8, int(62 * s)), tcol)
    rr(d, C0, cx - 220 * s, cy - 285 * s, cx + 20 * s, cy - 235 * s, 12 * s, fill=(60, 66, 92, 255))
    circ(d, C0, cx, cy + 40 * s, 200 * s, fill=(170, 176, 196, 255))
    circ(d, C0, cx, cy + 40 * s, 170 * s, fill=water + (255,))
    a0 = t * 4.0 * spin
    for j in range(3):  # blanket folds tumbling
        a = a0 + j * 2.1
        pts = []
        for k in range(7):
            aa = a + k * 0.22
            rad = (95 + 40 * math.sin(k * 1.3)) * s
            pts.append(cxy(C0, cx + rad * math.cos(aa), cy + 40 * s + rad * math.sin(aa)))
        d.line(pts, fill=BLANKET + (255,), width=lw(34 * s))
    for i in range(mites):
        aa = a0 * 0.6 + i * (2 * math.pi / max(1, mites))
        rad = (60 + 50 * ((i * 37) % 5) / 5) * s
        mite(d, cx + rad * math.cos(aa), cy + 40 * s + rad * math.sin(aa), 1.4 * s, dead, t)
    circ(d, C0, cx, cy + 40 * s, 170 * s, outline=(255, 255, 255, 140), width=lw(6))


def grid100(d, r, kill_at, nd, t0=0.0):
    """10x10 mites; the first nd (scattered) turn dead after kill_at."""
    order = [(i * 37) % 100 for i in range(100)]
    deadset = set(order[:nd])
    for i in range(100):
        x = 225 + (i % 10) * 70; y = 500 + (i // 10) * 62
        k = kpop(r, t0 + (i % 10) * 0.02 + (i // 10) * 0.02, .2)
        if k <= 0:
            continue
        mite(d, x, y, 0.95 * k, (i in deadset) and r > kill_at, r)


def thermo(d, cx, cy, lev, col=HOT, s=1.0):
    rr(d, C0, cx - 34 * s, cy - 300 * s, cx + 34 * s, cy + 160 * s, 34 * s, fill=(250, 250, 252, 255))
    circ(d, C0, cx, cy + 190 * s, 70 * s, fill=col + (255,))
    top = cy + 160 * s - 440 * s * lev
    rr(d, C0, cx - 18 * s, top, cx + 18 * s, cy + 170 * s, 18 * s, fill=col + (255,))


# ---------------- scenes ----------------
def sHook(r, im, d):  # 0 s: washer spinning at 40°, slow zoom, mites riding the blanket (answer hidden)
    panel(d, BG1)
    z = 1.0 + 0.10 * ez(r / 3.0)
    washer(d, 540, 760, 1.05 * z, r, "40°", YEL, 1.0, mites=6 if r > 0.6 else 0)
    if r > 1.6:
        emo(im, 830, 520, 110 * kpop(r, 1.6, .3) + 5 * math.sin(r * 8), "😨")


def sSix(r, im, d):  # 백 마리 중 여섯 마리만 죽거든요 (첫 보상, 쉬운 결과어)
    panel(d, (46, 40, 76))
    grid100(d, r, 0.9, 6)
    pill(d, C0, 540, 410, "100마리 중", 62, WHITE, INK, sc=kpop(r, 0.05))
    if r > 0.9:
        pill(d, C0, 540, 1150, "6마리만 죽어요", 64, YEL, INK, sc=kpop(r, 0.9, .35))


def sStudy(r, im, d):  # 연세대 연구팀이 직접 빨아 보고 확인했어요
    panel(d, BG1)
    washer(d, 330, 790, 0.62, r, "40°", YEL, 1.0)
    washer(d, 750, 790, 0.62, r, "60°", HOT, 1.0)
    emo(im, 540, 470, 140 * kpop(r, 0.1, .3), "🔬")
    if r > 0.8:
        pill(d, C0, 540, 1110, "연세대 연구팀 실험", 58, YEL, INK, sc=kpop(r, 0.8))


def s60(r, im, d):  # 육십 도로 빨았더니, 전부 죽었어요
    panel(d, (60, 44, 64))
    lev = 0.45 + 0.4 * ez((r - 0.1) / 0.8)
    thermo(d, 200, 760, lev, HOT, 0.9)
    t = "60°" if r > 0.7 else "40°"
    pill(d, C0, 200, 420, t, 70, HOT if r > 0.7 else YEL, INK, sc=kpop(r, 0.7, .3) if r > 0.7 else 1.0)
    for i in range(20):
        x = 400 + (i % 5) * 110; y = 560 + (i // 5) * 110
        mite(d, x, y, 1.4, r > 1.0 + (i % 5) * 0.05, r)
    if r > 1.4:
        stamp(d, C0, 620, 1100, "전부 죽음", r, 1.4, RED, 60)


def sMayo(r, im, d):  # 메이요 클리닉도, 오십사 도 넘는 물로 매주 빨래를 권해요
    panel(d, BG1)
    pill(d, C0, 540, 440, "54도 이상", 80, HOT, INK, sc=kpop(r, 0.05))
    rr(d, C0, 230, 600, 850, 1000, 30, fill=(250, 250, 252, 255))
    days = ["월", "화", "수", "목", "금", "토", "일"]
    for i, s in enumerate(days):
        x = 290 + i * 83
        txt(d, C0, x, 660, s, 40, INK)
        circ(d, C0, x, 800, 30, outline=(200, 204, 216, 255), width=lw(4))
    k = kpop(r, 0.8, .3)
    if k > 0:
        emo(im, 290 + 6 * 83, 800, 90 * k, "🧺")
        badge(d, C0, 290 + 6 * 83 + 40, 750, 30 * k, GREEN, "check", min(1.0, k))
    if r > 1.2:
        pill(d, C0, 540, 930, "일주일에 한 번", 52, YEL, INK, sc=kpop(r, 1.2))
    if r > 1.8:
        pill(d, C0, 540, 1110, "메이요 클리닉", 46, WHITE, INK, sc=kpop(r, 1.8))


def sDryer(r, im, d):  # 뜨거운 물이 안 되면, 건조기 고온에 십오 분 이상
    panel(d, (40, 50, 84))
    washer(d, 540, 780, 0.9, r * 1.6, "고온", HOT, 1.0, water=(255, 170, 110))
    for i in range(3):  # heat waves
        yy = 430 + 6 * math.sin(r * 6 + i)
        x = 400 + i * 140
        d.line([cxy(C0, x, yy + 40), cxy(C0, x + 20, yy + 10), cxy(C0, x, yy - 20), cxy(C0, x + 20, yy - 50)], fill=HOT + (255,), width=lw(8))
    if r > 0.9:
        pill(d, C0, 540, 1150, "건조기 15분 이상", 60, YEL, INK, sc=kpop(r, 0.9))


def sLabel(r, im, d):  # 단, 이불 라벨에 몇 도까지 되는지 먼저 보세요
    panel(d, BG1)
    rr(d, C0, 330, 470, 750, 1090, 26, fill=(250, 250, 252, 255))
    # wash-tub symbol with temperature
    P = lambda x, y: cxy(C0, x, y)
    d.polygon([P(400, 600), P(680, 600), P(650, 760), P(430, 760)], outline=INK + (255,), width=lw(8))
    d.line([P(395, 600), P(430, 570), P(470, 600), P(510, 570), P(550, 600), P(590, 570), P(630, 600), P(685, 600)], fill=INK + (255,), width=lw(6))
    txt(d, C0, 540, 690, "60", 70, INK)
    for i in range(3):
        rr(d, C0, 390, 840 + i * 70, 690, 870 + i * 70, 10, fill=(225, 228, 236, 255))
    k = ez((r - 0.3) / 0.7)
    if k > 0:
        rr(d, C0, 380, 560, 700, 790, 22, outline=RED + (255,), width=lw(8))
        emo(im, 820 - 100 * (1 - k), 640, 140, "🔍")
    if r > 1.2:
        pill(d, C0, 540, 400, "라벨 먼저 확인", 60, YEL, INK, sc=kpop(r, 1.2))


def sShare(r, im, d):  # 이불 빨래하시는 부모님께 보내 드리세요
    panel(d, (46, 40, 76))
    emo(im, 380, 760, 220 * kpop(r, 0.1, .3), "👵")
    emo(im, 700, 760, 220 * kpop(r, 0.3, .3), "👴")
    if r > 0.8:
        emo(im, 860, 450, 140 * kpop(r, 0.8, .3), "📲")
        rings(d, C0, 860, 450, 70, r - 0.8, col=YEL, spread=40)
    if r > 1.2:
        pill(d, C0, 540, 1060, "부모님께 보내기", 60, YEL, INK, sc=kpop(r, 1.2))


def sEnd(r, im, d):  # 루프: 첫 장면과 같은 40도 세탁기
    panel(d, BG1)
    washer(d, 540, 760, 1.05, r, "40°", YEL, 1.0, mites=6)
    emo(im, 830, 470, 110 * kpop(r, 0.6, .25), "🔔")


SPOKEN = [
    "이불 빨래 사십 도면, 진드기 대부분 살아남아요.",
    "백 마리 중에, 여섯 마리만 죽거든요.",
    "연세대 연구팀이 직접 빨아 보고 확인했어요.",
    "그런데 육십 도로 빨았더니, 전부 죽었어요.",
    "메이요 클리닉도, 오십사 도 넘는 물로 매주 빨라고 해요.",
    "뜨거운 물이 안 되는 이불은, 건조기 고온에 십오 분 이상.",
    "단, 이불 라벨에 몇 도까지 되는지 먼저 보세요.",
    "이불 빨래하시는 부모님께 보내 드리세요!",
    "팔로우하면, 매일 하나씩 알려 드릴게요.",
]
EMOTIONS = ["steady"] * 9
BREATHS = (2, 5)
LINES = [
    ("", None, None, sHook),
    ("", [("100마리 중", W_)], [("6마리만", Y_), (" 죽거든요", W_)], sSix),
    ("", [("연세대 연구팀", Y_), ("이", W_)], [("직접 빨아 보고 확인", W_)], sStudy),
    ("", [("그런데 ", W_), ("60도", Y_), ("로 빨았더니", W_)], [("전부 죽었어요", Y_)], s60),
    ("", [("메이요 클리닉도", W_)], [("54도", Y_), (" 넘는 물로 ", W_), ("매주", Y_)], sMayo),
    ("", [("뜨거운 물이 안 되면", W_)], [("건조기 고온 ", W_), ("15분", Y_), (" 이상", W_)], sDryer),
    ("", [("단, 이불 ", W_), ("라벨", Y_), ("에", W_)], [("몇 도까지 되는지 먼저", W_)], sLabel),
    ("", [("이불 빨래하시는 ", W_), ("부모님께", Y_)], [("보내 드리세요", W_)], sShare),
    ("", [("팔로우", Y_), ("하면", W_)], [("매일 하나씩 알려 드려요", W_)], sEnd),
]
T = (("이불 빨래 40도로 돌리면", W_), (" 진드기 그대로", Y_))
Q = [[[("이불 빨래", W_)], [("40도면", Y_)]], [[("진드기", W_)], [("살아남아요", Y_)]]]
EV = lambda s: [("whoosh", s[0] + 0.05), ("pop", s[0] + 0.6, 900), ("pop", s[0] + 1.3, 1100), ("thud", s[0] + 1.6, .5),
                ("pop", s[1] + 0.05, 800), ("thud", s[1] + 0.9, .5), ("pop", s[1] + 0.95, 1000),
                ("pop", s[2] + 0.1, 900), ("pop", s[2] + 0.8, 1000),
                ("whoosh", s[3] + 0.1), ("pop", s[3] + 0.7, 1100), ("thud", s[3] + 1.4, .6), ("yes", s[3] + 1.5),
                ("pop", s[4] + 0.05, 900), ("pop", s[4] + 0.8, 1000), ("pop", s[4] + 1.2, 800), ("pop", s[4] + 1.8, 900),
                ("whoosh", s[5] + 0.2), ("pop", s[5] + 0.9, 1000),
                ("whoosh", s[6] + 0.3), ("pop", s[6] + 1.2, 900),
                ("pop", s[7] + 0.1, 800), ("pop", s[7] + 0.8, 1000), ("yes", s[7] + 1.2),
                ("pop", s[8] + 0.2, 1000)]
EP = build(52, "ep52", LINES, T, Q, EV, qsize=104, qys=(1360, 1470), spoken=SPOKEN, emotions=EMOTIONS, breaths=BREATHS)
from sangsik2 import put, line_img, F, IY0, SHIFT


def _center_q(im, t):  # word-by-word pang; strongest on '40도면' and '살아남아요' (H17)
    if t >= EP.qend:
        return
    out = 1 - ease((t - (EP.qend - 0.2)) / 0.2)
    rows, ys, size = EP.qhook
    tmp = ImageDraw.Draw(Image.new("RGBA", (4, 4))); f = F(size); idx = 0
    hits = [0.05, 0.7, 1.35, 1.8]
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
    main(EP, "e52")
