import html, os, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("roadmap", os.path.join(HERE, "roadmap-data.py")); r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
esc = html.escape
ROOT = os.path.dirname(HERE)
ST = {"ready": "✅ 已完成", "next": "⏭ 下一套", "plan": "○ 规划中"}

# ---------- ROADMAP.md ----------
md = ["# AI 智能体工作台 · 路线图", "", "极极猫AI 出品。以下 40 套电商 AI 工作流使用本地模拟数据。", "",
      "| 编号 | 工作流 | 视觉风格 | 主要交互 | 状态 |", "|---|---|---|---|---|"]
for gid, gname in r.GROUPS:
    md.append(f"| | **{gid} · {gname}** | | | |")
    for no, group, name, bg, accent, style, feature, status in r.T:
        if group == gid:
            md.append(f"| {no} | [{name}](./{r.LINKS[no]}) | {style} | {feature} | {ST[status]} |")
md.append("")
open(f"{ROOT}/ROADMAP.md", "w").write("\n".join(md))


# 每张截图卡都是指向模板的原生链接。
from pathlib import Path
groups = dict(r.GROUPS)
cards = []
# 首页按选定顺序展示这六套，其余模板沿用路线图顺序。
featured = ["02", "12", "13", "14", "15", "16"]
rank = {no: index for index, no in enumerate(featured)}
gallery_rows = sorted(r.T, key=lambda row: rank.get(row[0], len(rank)))
for no, group, name, bg, accent, style, feature, status in gallery_rows:
    if status != "ready":
        continue
    link = esc(r.LINKS[no], quote=True)
    title = esc(name)
    category = esc(groups[group])
    search = esc(" ".join([no, name, groups[group], style, feature]), quote=True)
    fin = '<b class="fin">FINALE</b>' if no == "40" else ""
    cards.append(f"""
    <a class="card" href="{link}" aria-labelledby="title-{no}" data-group="{group}" data-find="{search}">
      <div class="win">
        <div class="win-bar"><span class="win-id"><i></i>No.{no}</span><span class="win-cat">{category}{fin}</span></div>
        <div class="screen"><img src="docs/previews/{no}.jpg" loading="lazy" width="1280" height="800" alt="{title}电商 AI 工作流界面预览"></div>
      </div>
      <div class="card-body"><h2 id="title-{no}">{title}</h2><span class="card-open" aria-hidden="true">打开工作流 ↗</span></div>
    </a>""")
nav = "".join(f'<button class="filter" data-group="{g}">{esc(n)}</button>' for g,n in r.GROUPS)
flow_desc = getattr(r, "FLOW_DESC", {})
flows = []
for g, gname in r.GROUPS:
    count = sum(1 for row in r.T if row[1] == g and row[7] == "ready")
    flows.append(f"""
    <button class="flow" type="button" data-jump="{g}" data-letter="{g}" aria-label="查看{esc(gname)}的 {count} 套电商 AI 工作流">
      <span class="flow-top"><i>{g}</i><em>{count} 套</em></span>
      <strong>{esc(gname)}</strong>
      <span class="flow-desc">{esc(flow_desc.get(g, ""))}</span>
      <span class="flow-go">查看这 {count} 套 <b aria-hidden="true">→</b></span>
    </button>""")
page = Path(HERE, "home.tpl.html").read_text()
Path(ROOT, "index.html").write_text(page.replace("{{CARDS}}", "".join(cards)).replace("{{FLOWS}}", "".join(flows)).replace("{{DONE}}", str(len(cards))).replace("{{NAV}}", nav))
print(f"已生成 {len(cards)} 张工作流预览卡，{len(flows)} 个工作流入口")
