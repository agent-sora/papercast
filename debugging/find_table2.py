import pymupdf, re, sys

pid = "2612.41368"
doc = pymupdf.open(f"episodes/feed/meta/{pid}.pdf")
print("pages:", doc.page_count)
pat = re.compile(r"Table 2|Base Model|Static Pass|Task x Harness|Task \u00d7|Hybrid|MCPMark|AutomationBench|SkillsBench")
for p in range(12, 20):
    t = doc[p].get_text()
    if pat.search(t):
        print("===== page", p, "=====")
        for ln in t.splitlines():
            s = ln.strip()
            if re.search(r"Table 2|Base Model|Static Pass|Harness|Hybrid|MCPMark|Automation|Skills|\b[0-9]+\.[0-9]{2}\b", s):
                print(s)
