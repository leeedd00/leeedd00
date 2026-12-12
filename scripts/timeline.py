"""README의 Education & Experience 타임라인 SVG 생성.

항목을 바꾼 뒤 `python3 scripts/timeline.py` 를 실행하면
assets/timeline-light.svg, assets/timeline-dark.svg 가 다시 만들어진다.
"""
from pathlib import Path

ITEMS = [  # (기간, 구분, 내용) 최신순
    ("2026.07", "창업", "모두의 창업 1차 1라운드 선정 (Keeping)"),
    ("2026.06 – 2026.07", "연구", "Purdue University 빅데이터 해외 연구 프로그램"),
    ("2026.03 – 2026.06", "프로젝트", "Keeping 고도화"),
    ("2025.11 – 2025.12", "창업", "동남권 린스타트업 스쿨 MVP 외주 발주 · 관리"),
    ("2025.09 – 2025.12", "프로젝트", "Keeping 1차"),
    ("2025.07 – 2025.08", "어학연수", "De La Salle University"),
    ("2025.01 – 2025.12", "학생회", "유통물류학과 학생회 총무"),
    ("2024.09 – 2024.12", "동아리", "동남권 창업동아리 「SS」 대표"),
    ("2023.03 – 현재", "학력", "경상국립대학교 스마트유통물류학과 & 컴퓨터공학 복수전공"),
]

THEMES = {
    "light": dict(line="#d0d7de", dot="#4F46E5", ring="#ffffff", date="#59636e", text="#1f2328", pill_bg="#eef2ff", pill_fg="#4F46E5"),
    "dark":  dict(line="#3d444d", dot="#818cf8", ring="#0d1117", date="#9198a1", text="#e6edf3", pill_bg="#1f2440", pill_fg="#a5b4fc"),
}

W, ROW, TOP = 760, 54, 16
X_DATE, X_LINE, X_TEXT = 158, 184, 206
PILL_FONT, PILL_H, PILL_PAD, PILL_GAP = 11, 20, 8, 10
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Apple SD Gothic Neo', 'Malgun Gothic', 'Noto Sans KR', Helvetica, Arial, sans-serif"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def pill_width(label: str) -> int:
    return len(label) * PILL_FONT + PILL_PAD * 2  # 한글 기준 대략값


def render(c: dict) -> str:
    h = TOP * 2 + ROW * len(ITEMS)
    y0, y1 = TOP + ROW // 2, TOP + ROW // 2 + ROW * (len(ITEMS) - 1)
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" font-family="{FONT}">',
        f'<line x1="{X_LINE}" y1="{y0}" x2="{X_LINE}" y2="{y1}" stroke="{c["line"]}" stroke-width="2"/>',
    ]
    for i, (date, kind, text) in enumerate(ITEMS):
        y = TOP + ROW // 2 + ROW * i
        pw = pill_width(kind)
        out.append(f'<circle cx="{X_LINE}" cy="{y}" r="7" fill="{c["ring"]}"/>')
        out.append(f'<circle cx="{X_LINE}" cy="{y}" r="5" fill="{c["dot"]}"/>')
        out.append(f'<text x="{X_DATE}" y="{y}" text-anchor="end" dominant-baseline="central" font-size="13" fill="{c["date"]}">{esc(date)}</text>')
        out.append(f'<rect x="{X_TEXT}" y="{y - PILL_H // 2}" width="{pw}" height="{PILL_H}" rx="{PILL_H // 2}" fill="{c["pill_bg"]}"/>')
        out.append(f'<text x="{X_TEXT + pw / 2}" y="{y}" text-anchor="middle" dominant-baseline="central" font-size="{PILL_FONT}" font-weight="700" fill="{c["pill_fg"]}">{esc(kind)}</text>')
        out.append(f'<text x="{X_TEXT + pw + PILL_GAP}" y="{y}" dominant-baseline="central" font-size="15" font-weight="600" fill="{c["text"]}">{esc(text)}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    for name, colors in THEMES.items():
        (root / "assets" / f"timeline-{name}.svg").write_text(render(colors), encoding="utf-8")
        print("wrote", f"assets/timeline-{name}.svg")
