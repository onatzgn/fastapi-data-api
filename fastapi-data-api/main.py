from fastapi import FastAPI
import sqlite3

app = FastAPI(title='Hello Data API', version='1.0.0')

DB_PATH = 'db.sqlite'

@app.get('/health')
def health():
    return {'status': 'ok'}

@app.get('/stats')
def stats():
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    cur.execute('SELECT COUNT(*) FROM orders;')
    total_rows = cur.fetchone()[0]

    cur.execute("SELECT ROUND(COALESCE(SUM(net_amount),0), 2) FROM orders WHERE status='Delivered';")
    delivered_net_revenue = cur.fetchone()[0]

    cur.execute("""
        SELECT ROUND(
          100.0 * SUM(CASE WHEN status IN ('Returned','Cancelled') THEN 1 ELSE 0 END) / COUNT(*),
        2)
        FROM orders;
    """)
    return_cancel_rate_pct = cur.fetchone()[0]

    con.close()

    return {
        'total_rows': total_rows,
        'delivered_net_revenue': delivered_net_revenue,
        'return_cancel_rate_pct': return_cancel_rate_pct
    }
