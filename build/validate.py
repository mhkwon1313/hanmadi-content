# content.json 형식 검사. 앱이 읽다가 깨지지 않도록 올리기 전에 꼭 실행해요.
import json, sys, re, datetime
p = sys.argv[1] if len(sys.argv) > 1 else "content.json"
c = json.load(open(p, encoding="utf-8"))
err = []
def need(o, keys, where):
    for k in keys:
        if k not in o or o[k] in (None, ""):
            err.append(f"{where}: '{k}' 없음")
if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", c.get("date", "")): err.append("date 형식 오류")
hot = c.get("hot", []); tr = c.get("trends", [])
if len(hot) != 5: err.append(f"hot은 5개여야 해요 (지금 {len(hot)})")
if len(tr) < 8: err.append(f"trends는 8개 이상 (지금 {len(tr)})")
for i, h in enumerate(hot):
    w = f"hot[{i}]"
    need(h, ["date", "w", "s", "links", "o", "f", "t", "info"], w)
    if len(h.get("f", [])) != 2: err.append(f"{w}: f는 2개")
    inf = h.get("info", {}); need(inf, ["q", "list", "say", "src"], w + ".info")
    if len(inf.get("list", [])) != 3: err.append(f"{w}: info.list는 3개")
    if h.get("date", "") > c.get("date", ""): err.append(f"{w}: 기사 날짜가 게시일보다 늦어요")
for i, x in enumerate(tr):
    w = f"trends[{i}]"
    need(x, ["src", "name", "cat", "what", "links", "o", "f", "t"], w)
    if x.get("src") not in ("유튜브", "인스타그램", "스레드", "뉴스"): err.append(f"{w}: src 값 오류")
    if len(x.get("f", [])) != 2: err.append(f"{w}: f는 2개")
for g in c.get("aud", []):
    need(g, ["t", "n", "items"], "aud")
    for it in g.get("items", []): need(it, ["h", "o", "f", "tip"], "aud." + g.get("t", ""))
for item in hot + tr:
    for l in item.get("links", []):
        if not str(l.get("u", "")).startswith("https://"): err.append(f"링크 오류: {l}")
if "ㅋㅋ" in json.dumps(c, ensure_ascii=False): err.append("ㅋㅋ 사용 금지")
print("\n".join(err) if err else f"OK {c['date']} hot {len(hot)} trends {len(tr)} aud {len(c.get('aud', []))}")
sys.exit(1 if err else 0)
