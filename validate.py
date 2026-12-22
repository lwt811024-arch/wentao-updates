import sys,json,hashlib,re,pathlib
p=pathlib.Path
m=json.loads(p("update.json").read_text(encoding="utf8"))
data=p("Wentao.bin").read_bytes()
if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+",sys.argv[1]) or "v"+m["versionName"]!=sys.argv[1] or m["package"]!="lin.banquet":raise ValueError("Wrong version")
if data.startswith(b"PK") or len(data)!=m["size"]+28 or hashlib.sha256(data).hexdigest()!=m["encryptedSha256"]:raise ValueError("Bad payload")
if len(sys.argv)>2:
    old=json.loads(p(sys.argv[2]).read_text(encoding="utf8"))
    if m["versionCode"]<=old["versionCode"] or tuple(map(int,m["versionName"].split(".")))<=tuple(map(int,old["versionName"].split("."))):raise ValueError("Cannot downgrade")

