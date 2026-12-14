from pytm import TM, Server, Datastore, Actor, Dataflow, Boundary

tm = TM("Lab1 Demo")
tm.isOrdered = True

internet = Boundary("Internet")
corp_net = Boundary("CorpNet")

user = Actor("User", inBoundary=internet, description="Кінцевий користувач")
web = Server("WebServer", inBoundary=corp_net, OS="Linux", isHardened=False)
db = Datastore("DB", inBoundary=corp_net, isEncrypted=False, storesPII=True)

http = Dataflow(user, web, "HTTP", protocol="HTTP", dstPort=80, isEncrypted=False)
sql = Dataflow(web, db, "SQL", protocol="TCP", dstPort=5432, isEncrypted=False)

web.authenticatesSource = False
db.isSQL = True

if __name__ == "__main__":
    tm.process()
    threats = getattr(tm, "threats", None) or getattr(tm, "_threats", [])
    print(f"Threats found: {len(threats)}")
    for idx, t in enumerate(threats, start=1):
        tid = getattr(t, "unique_id", None) or getattr(t, "SID", f"T-{idx}")
        cat = getattr(t, "stride", None) or getattr(t, "category", "STRIDE")
        desc = getattr(t, "description", None) or getattr(t, "details", str(t))
        mits = getattr(t, "mitigations", None) or []
        mits_str = ", ".join(str(m) for m in mits) if mits else "див. рекомендації"
        print(f"- [{tid}] ({cat}) {desc} [mitigations: {mits_str}]")
