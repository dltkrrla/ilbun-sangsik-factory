"""51편 - 감기약에 해열제까지, 간이 위험해요 (종합감기약·해열진통제에 같은 성분 아세트아미노펜 → 중복 복용)
주제 아레나 2026-12-02 (100개, 10관점 서브에이전트) 결승 승자 '버스 비상망치 모서리'(미스터리, 19)가 3단계 사실 확인에서 탈락
(버스 창은 '어디든 골라 치라'는 안내(IBS)뿐, '가운데 치면 안 깨진다'는 공식 근거 없음 — 승용차 강화유리 실험의 연구원 설명만 있음)
→ 준우승 '감기약 + 해열제 중복'(몸, 5·4·5·5 = 19)으로 제작. 8강 이상은 docs/ARENA.md 참고.
사실:
- 아세트아미노펜 성인 1일 최고 4g. 이미 먹는 약에 이 성분이 있는지 확인해 모르고 권장량 이상 먹지 않도록 주의.
  예: 아세트아미노펜이 든 종합감기약 + 아세트아미노펜 진통제. 중복 과량·매일 3잔 이상 음주 시 심각한 간 손상.
  포함 여부는 외부 포장·첨부문서에서 확인 (식품의약품안전청 매뉴얼, 정책브리핑 2010-07-08
  https://www.korea.kr/news/policyNewsView.do?newsId=148696210)
- 성인 1회 300~1,000mg, 1일 3~4회 · 같은 성분 제품이 많아 중복·과다복용 시 부작용 · "아세트아미노펜이 포함된 약은
  한번에 한가지만 복용하세요!" (식품의약품안전처, 정책브리핑 2021-03-29 https://www.korea.kr/news/policyNewsView.do?newsId=148885516)
- 독성 용량이면 간 손상 · 대부분의 과용량은 즉각적인 증상이 없음, 1단계에선 증상이 전혀 없는 사람이 많음
  (MSD 매뉴얼 일반인용 '아세트아미노펜 중독', 2026-03-11 업데이트
  https://www.msdmanuals.com/ko/home/부상-및-중독/중독/아세트아미노펜-중독)
- 500mg 정제 8알 = 4,000mg (계산)
그대로(지난 편과 같게): 평면 그림 · steady 목소리 · 결과형 손해 첫 문장(H19) · 첫 화면 글자 한 덩어리(아래 자막에 첫 문장만) ·
단어별 팡, 강조 단어에 가장 크게(H17) · 첫 장면 가운데 약 상자(H15) · 끝 = 첫 장면(H13) · 마지막 '부모님께'(L10).
바꿀 것 1개 (플레이북 12/2 '다음 영상 방향' 1): H18 — 첫 보상 줄을 3초 안에 쉬운 결과어로("둘 다 같은 성분이 들어 있거든요"),
성분 이름(개념어)은 그 뒤 줄로, 첫 문장 약속 범위('감기약 + 해열제 → 간') = 답의 범위(L31)."""
import math
from PIL import Image, ImageDraw
from kit import *
from vtl import build, main

BG1 = (34, 40, 70)
BOX_A = (90, 170, 255)    # 종합감기약 상자
BOX_B = (255, 150, 90)    # 해열진통제 상자
CHIP = (90, 220, 170)     # 같은 성분 칩
LIVER = (176, 74, 70)
PILLC = (250, 250, 246)


def ez(k):
    k = max(0.0, min(1.0, k)); return k * k * (3 - 2 * k)


def lw(v):
    return max(2, int(v * C0[0] * SC))


def medbox(d, cx, cy, col, label, s=1.0, chip=0.0, t=0.0):
    """Medicine box (front): coloured body, white band with name, pill icon; optional green ingredient chip."""
    rr(d, C0, cx - 150 * s, cy - 210 * s, cx + 150 * s, cy + 210 * s, 26 * s, fill=col + (255,))
    rr(d, C0, cx - 150 * s, cy - 70 * s, cx + 150 * s, cy + 50 * s, 0, fill=(255, 255, 255, 255))
    txt(d, C0, cx, cy - 10 * s, label, max(8, int(52 * s)), INK)
    for i in range(3):
        circ(d, C0, cx - 70 * s + i * 70 * s, cy + 125 * s, 24 * s, fill=PILLC + (255,))
    if chip > 0:
        k = chip
        circ(d, C0, cx, cy - 145 * s, 46 * s * k, fill=CHIP + (255,))
        txt(d, C0, cx, cy - 145 * s, "A", max(8, int(52 * s * k)), INK)


def tablets(d, cx, cy, n, s=1.0, gap=96, t=0.0, col=PILLC, start=0.0):
    w = gap * (n - 1)
    for i in range(n):
        k = kpop(t, start + i * 0.12, .2)
        if k <= 0:
            continue
        x = cx - w / 2 + i * gap
        circ(d, C0, x, cy, 40 * s * k, fill=col + (255,))
        d.line([cxy(C0, x - 26 * s * k, cy), cxy(C0, x + 26 * s * k, cy)], fill=(200, 200, 205, 255), width=lw(5))


def liver(d, cx, cy, s=1.0, col=LIVER, crack=0.0):
    P = lambda x, y: cxy(C0, cx + x * s, cy + y * s)
    d.polygon([P(-260, -60), P(-150, -150), P(40, -170), P(240, -130), P(270, -60), P(160, 40), P(-20, 120), P(-200, 90)], fill=col + (255,))
    d.polygon([P(-230, -55), P(-150, -125), P(0, -140)], fill=(205, 110, 100, 255))
    if crack > 0:
        pts = [(-40, -150), (-10, -90), (-50, -40), (0, 20), (-30, 80)]
        n = max(2, int(len(pts) * crack))
        d.line([P(*p) for p in pts[:n]], fill=(30, 20, 30, 255), width=lw(10))


# ---------------- scenes ----------------
def sHook(r, im, d):  # 0 s: two boxes meet in the middle, slow zoom (answer hidden: no ingredient yet)
    panel(d, BG1)
    z = 1.0 + 0.08 * ez(r / 2.6)
    k = ez(r / 0.9)
    medbox(d, 540 - 190 * k * z, 790, BOX_A, "종합감기약", 0.95 * z)
    if r > 0.5:
        xb = 1300 - (1300 - (540 + 190 * z)) * ez((r - 0.5) / 0.6)
        medbox(d, xb, 790, BOX_B, "해열제", 0.95 * z)
    if r > 1.1:
        pill(d, C0, 540, 480, "+", 90, YEL, INK, sc=kpop(r, 1.1, .3))
    if r > 1.7:
        emo(im, 540, 1080, 120 * kpop(r, 1.7, .3) + 6 * math.sin(r * 8), "😟")


def sSame(r, im, d):  # 둘 다 같은 성분이 들어 있거든요 (첫 보상, 쉬운 결과어)
    panel(d, (46, 40, 76))
    medbox(d, 330, 790, BOX_A, "종합감기약", 0.9, chip=kpop(r, 0.2, .3))
    medbox(d, 750, 790, BOX_B, "해열제", 0.9, chip=kpop(r, 0.45, .3))
    if r > 0.7:
        d.line([cxy(C0, 330, 640), cxy(C0, 540, 560), cxy(C0, 750, 640)], fill=CHIP + (255,), width=lw(8))
        pill(d, C0, 540, 470, "같은 성분", 80, YEL, INK, sc=kpop(r, 0.7, .35))


def sName(r, im, d):  # 바로 아세트아미노펜. 해열제에도, 종합감기약에도 들어 있어요
    panel(d, BG1)
    k = kpop(r, 0.05, .35)
    circ(d, C0, 540, 650, 150 * k, fill=CHIP + (255,))
    txt(d, C0, 540, 650, "A", max(8, int(160 * k)), INK)
    pill(d, C0, 540, 880, "아세트아미노펜", 72, WHITE, INK, sc=kpop(r, 0.3))
    if r > 1.0:
        for x, col, lab, t0 in ((300, BOX_B, "해열제", 1.0), (780, BOX_A, "감기약", 1.4)):
            kk = kpop(r, t0, .3)
            rr(d, C0, x - 120 * kk, 1020 - 70 * kk, x + 120 * kk, 1020 + 70 * kk, 20 * kk, fill=col + (255,))
            txt(d, C0, x, 1020, lab, max(8, int(46 * kk)), INK)
            badge(d, C0, x + 110 * kk, 960, 36 * kk, GREEN, "check", min(1.0, kk))


def sDouble(r, im, d):  # 따로따로 먹으면, 같은 약을 두 번 먹는 셈이에요
    panel(d, (40, 50, 84))
    tablets(d, 540, 640, 3, 1.0, 110, r, CHIP, 0.0)
    if r > 0.8:
        tablets(d, 540, 800, 3, 1.0, 110, r, CHIP, 0.8)
        pill(d, C0, 540, 470, "× 2", 96, RED, WHITE, sc=kpop(r, 1.2, .35))
    if r > 1.6:
        stamp(d, C0, 540, 1000, "같은 약 두 번", r, 1.6, RED, 56)


def sMax(r, im, d):  # 하루 최대 사천 밀리그램, 오백 밀리그램 알약 여덟 알이 끝이에요
    panel(d, (52, 44, 84))
    pill(d, C0, 540, 440, "하루 최대 4,000mg", 66, YEL, INK, sc=kpop(r, 0.05))
    for i in range(8):
        k = kpop(r, 0.5 + i * 0.13, .2)
        if k <= 0:
            continue
        x = 220 + (i % 4) * 213; y = 700 + (i // 4) * 170
        circ(d, C0, x, y, 62 * k, fill=PILLC + (255,))
        txt(d, C0, x, y, "500", max(8, int(34 * k)), INK)
    if r > 1.7:
        pill(d, C0, 540, 1050, "500mg × 8개", 62, WHITE, INK, sc=kpop(r, 1.7))


def sLiver(r, im, d):  # 넘기면 간이 크게 다칠 수 있는데, 처음엔 아무 증상이 없어요
    panel(d, (60, 44, 64))
    sh = 5 * math.sin(r * 30) * (r > 0.6)
    liver(d, 540 + sh, 720, 1.25, crack=ez((r - 0.3) / 0.8))
    if r > 0.3:
        badge(d, C0, 800, 520, 56, RED, "x", kpop(r, 0.4, .3))
    if r > 1.5:
        pill(d, C0, 540, 1010, "처음엔 증상 없음", 58, YEL, INK, sc=kpop(r, 1.5))
        emo(im, 270, 1010, 110 * kpop(r, 1.7, .3), "🤐")


def sLabel(r, im, d):  # 그래서 약 상자 뒤, 성분 칸을 꼭 보세요
    panel(d, BG1)
    rr(d, C0, 250, 480, 830, 1080, 30, fill=(250, 250, 252, 255))
    txt(d, C0, 540, 550, "성분", 56, INK)
    rows = ["아세트아미노펜", "클로르페니라민", "슈도에페드린", "카페인"]
    for i, s in enumerate(rows):
        y = 660 + i * 100
        rr(d, C0, 300, y - 34, 780, y + 34, 14, fill=(230, 232, 240, 255))
        txt(d, C0, 540, y, s, 44, INK)
    k = ez((r - 0.4) / 0.7)
    if k > 0:
        rr(d, C0, 290, 660 - 44, 790, 660 + 44, 18, outline=RED + (255,), width=lw(8))
        emo(im, 860 - 120 * (1 - k), 640, 150, "🔍")
    if r > 1.3:
        pill(d, C0, 540, 430, "약 상자 뒤 확인", 60, YEL, INK, sc=kpop(r, 1.3))


def sOne(r, im, d):  # 이 성분 든 약은, 한 번에 한 가지만! 식약처 안내예요
    panel(d, (40, 60, 90))
    medbox(d, 330, 800, BOX_A, "종합감기약", 0.75, chip=1.0)
    medbox(d, 750, 800, BOX_B, "해열제", 0.75, chip=1.0)
    badge(d, C0, 450, 600, 52, GREEN, "check", kpop(r, 0.4, .3))
    if r > 0.8:
        badge(d, C0, 870, 600, 52, RED, "x", kpop(r, 0.8, .3))
    pill(d, C0, 540, 430, "한 번에 하나만", 64, YEL, INK, sc=kpop(r, 0.1))
    if r > 1.5:
        pill(d, C0, 540, 1060, "식품의약품안전처", 48, WHITE, INK, sc=kpop(r, 1.5))


def sShare(r, im, d):  # 감기약 챙겨 드시는 부모님께 보내 드리세요
    panel(d, (46, 40, 76))
    emo(im, 380, 760, 220 * kpop(r, 0.1, .3), "👵")
    emo(im, 700, 760, 220 * kpop(r, 0.3, .3), "👴")
    if r > 0.8:
        emo(im, 860, 450, 140 * kpop(r, 0.8, .3), "📲")
        rings(d, C0, 860, 450, 70, r - 0.8, col=YEL, spread=40)
    if r > 1.2:
        pill(d, C0, 540, 1060, "부모님께 보내기", 60, YEL, INK, sc=kpop(r, 1.2))


def sEnd(r, im, d):  # 루프: 첫 장면과 같은 두 상자
    panel(d, BG1)
    medbox(d, 350, 790, BOX_A, "종합감기약", 0.95)
    medbox(d, 730, 790, BOX_B, "해열제", 0.95)
    pill(d, C0, 540, 480, "+", 90, YEL, INK, sc=kpop(r, 0.2, .3))
    emo(im, 860, 470, 110 * kpop(r, 0.6, .25), "🔔")


SPOKEN = [
    "감기약에 해열제까지, 간이 위험해요.",
    "둘 다 같은 성분이 들어 있거든요.",
    "바로 아세트아미노펜. 감기약에도 들어 있어요.",
    "따로따로 먹으면, 같은 약을 두 번 먹는 셈이에요.",
    "하루 최대 사천 밀리그램, 오백짜리로 여덟 개예요.",
    "넘기면 간이 다칠 수 있는데, 처음엔 증상도 없어요.",
    "그래서 약 상자 뒤, 성분 칸을 꼭 보세요.",
    "이 성분 든 약은, 한 번에 하나만! 식약처 안내예요.",
    "감기약 챙겨 드시는 부모님께 보내 드리세요!",
    "팔로우하면, 매일 하나씩 알려 드릴게요.",
]
EMOTIONS = ["steady"] * 10
BREATHS = (3, 6)
LINES = [
    ("", None, None, sHook),
    ("", [("둘 다 ", W_), ("같은 성분", Y_)], [("들어 있거든요", W_)], sSame),
    ("", [("바로 ", W_), ("아세트아미노펜", Y_)], [("감기약에도 들어 있어요", W_)], sName),
    ("", [("따로따로 먹으면", W_)], [("같은 약을 ", W_), ("두 번", Y_)], sDouble),
    ("", [("하루 최대 ", W_), ("4,000mg", Y_)], [("500mg짜리로 ", W_), ("8개", Y_)], sMax),
    ("", [("넘기면 ", W_), ("간 손상", Y_), (" 위험", W_)], [("처음엔 ", W_), ("증상이 없어요", Y_)], sLiver),
    ("", [("약 상자 뒤", W_)], [("성분", Y_), (" 칸을 꼭 보세요", W_)], sLabel),
    ("", [("이 성분 든 약은", W_)], [("한 번에 ", W_), ("하나만", Y_)], sOne),
    ("", [("감기약 드시는 ", W_), ("부모님께", Y_)], [("보내 드리세요", W_)], sShare),
    ("", [("팔로우", Y_), ("하면", W_)], [("매일 하나씩 알려 드려요", W_)], sEnd),
]
T = (("감기약 먹고 해열제 또 먹으면", W_), (" 간이 위험", Y_))
Q = [[[("감기약", W_)], [("+ 해열제", Y_)]], [[("간이", W_)], [("위험해요", Y_)]]]
EV = lambda s: [("pop", s[0] + 0.05, 700), ("whoosh", s[0] + 0.5), ("pop", s[0] + 1.1, 1100), ("thud", s[0] + 1.7, .5),
                ("pop", s[1] + 0.2, 900), ("pop", s[1] + 0.45, 1000), ("yes", s[1] + 0.7),
                ("pop", s[2] + 0.05, 800), ("pop", s[2] + 1.0, 900), ("pop", s[2] + 1.4, 1000),
                ("pop", s[3] + 0.1, 800), ("pop", s[3] + 0.8, 900), ("thud", s[3] + 1.2, .5),
                ("pop", s[4] + 0.05, 700), ("pop", s[4] + 1.7, 1000),
                ("thud", s[5] + 0.4, .6), ("no", s[5] + 0.5), ("pop", s[5] + 1.5, 900),
                ("whoosh", s[6] + 0.4), ("pop", s[6] + 1.3, 900),
                ("yes", s[7] + 0.4), ("no", s[7] + 0.8), ("pop", s[7] + 1.5, 800),
                ("pop", s[8] + 0.1, 800), ("pop", s[8] + 0.8, 1000), ("yes", s[8] + 1.2),
                ("pop", s[9] + 0.2, 1000)]
EP = build(51, "ep51", LINES, T, Q, EV, qsize=104, qys=(1360, 1470), spoken=SPOKEN, emotions=EMOTIONS, breaths=BREATHS)
from sangsik2 import put, line_img, F, IY0, SHIFT


def _center_q(im, t):  # word-by-word pang; strongest on '+ 해열제' and '위험해요' (H17)
    if t >= EP.qend:
        return
    out = 1 - ease((t - (EP.qend - 0.2)) / 0.2)
    rows, ys, size = EP.qhook
    tmp = ImageDraw.Draw(Image.new("RGBA", (4, 4))); f = F(size); idx = 0
    hits = [0.05, 0.6, 1.3, 1.6]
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
    main(EP, "e51")
