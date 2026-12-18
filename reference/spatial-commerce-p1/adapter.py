"""Offline PAYRAIL reservation/settlement fixture; integer synthetic minor units, not USDC.
Caller must hold BEGIN IMMEDIATE in the shared test SQLite transaction.
No raw keys, addresses, network, real money or transaction hash."""
def setup(db):
    db.execute("""CREATE TABLE IF NOT EXISTS reservations(
      request_id TEXT PRIMARY KEY, mandate_id TEXT NOT NULL, nonce TEXT NOT NULL,
      action_digest TEXT NOT NULL, authority_digest TEXT NOT NULL, amount INTEGER NOT NULL CHECK(amount>=0),
      state TEXT NOT NULL CHECK(state IN ('RESERVED','SIMULATED','RELEASED')),
      deadline INTEGER NOT NULL, reserved_at INTEGER NOT NULL, UNIQUE(mandate_id,nonce))""")
def reserve(db,r,m,action_digest,authority_digest,deadline,now):
    existing=db.execute("SELECT 1 FROM reservations WHERE mandate_id=? AND nonce=?",(r["mandate_id"],r["nonce"])).fetchone()
    if existing:return "REPLAY"
    used=db.execute("SELECT COALESCE(SUM(amount),0) FROM reservations WHERE mandate_id=? AND state IN ('RESERVED','SIMULATED')",(r["mandate_id"],)).fetchone()[0]
    if used+r["amount_minor"]>m["budget_minor"]:return "BUDGET_DENIED"
    db.execute("INSERT INTO reservations VALUES(?,?,?,?,?,?,'RESERVED',?,?)",(r["request_id"],r["mandate_id"],r["nonce"],action_digest,authority_digest,r["amount_minor"],deadline,now))
    return None
def lookup(db,request_id):
    return db.execute("SELECT action_digest,state,deadline,amount,reserved_at,authority_digest FROM reservations WHERE request_id=?",(request_id,)).fetchone()
def release(db,request_id):
    db.execute("UPDATE reservations SET state='RELEASED' WHERE request_id=? AND state='RESERVED'",(request_id,))
def settle(db,request_id):
    changed=db.execute("UPDATE reservations SET state='SIMULATED' WHERE request_id=? AND state='RESERVED'",(request_id,)).rowcount
    if changed!=1:return "SETTLEMENT_STATE"
    return None
