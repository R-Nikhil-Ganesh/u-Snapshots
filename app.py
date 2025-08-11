import os
from flask import Flask, render_template, request, redirect, flash, jsonify, Response
app = Flask(__name__)
from data import fetch_data, top_subreddits_30
from datetime import datetime
from sentiment import sentiment_analyzer 
import sqlite3
import praw, prawcore

app.secret_key = "cloudyrelic-dev"

def subreddit_status(subreddit_name):
    reddit = praw.Reddit(
        client_id = os.getenv("c_id"),
        client_secret = os.getenv("c_sec"),
        user_agent = os.getenv("user_ag")
    )
    try:
        subreddit1 = reddit.subreddit(subreddit_name)
        subreddit1.id  
        return "ok"
    except prawcore.exceptions.Forbidden:
        return "private_or_banned"
    except prawcore.exceptions.NotFound:
        return "not_found"
    except Exception as e:
        print("Unexpected error:", e)
        return "error"
    
    
@app.route('/',methods=['GET', 'POST'])
def index():
    con=sqlite3.connect("history.db")
    cursor=con.cursor()
    cursor.execute("create table if not exists history (id integer primary key autoincrement, subreddit text, a_t_s real, a_c_s real, v_t_s real, v_c_s real, timestamp text)")
    if request.method == 'POST':
        subreddit= request.args.get('subreddit') or request.form.get('subreddit',"").strip()
        status=subreddit_status(subreddit)

        if status == "ok":
            fetch=fetch_data(subreddit)
            stuff= sentiment_analyzer(fetch)
            ts = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            cursor.execute("insert into history(subreddit,a_t_s,a_c_s,v_t_s,v_c_s,timestamp) values (?,?,?,?,?,?)",(subreddit,stuff["average_title_sentiment"],stuff["average_comment_sentiment"],stuff["variance_title_sentiment"],stuff["variance_comment_sentiment"],ts))
            con.commit()
            con.close()
            return render_template('results.html', data=stuff, subreddit=subreddit)
        elif status == "private_or_banned":
            flash("subreddit is private or banned.")
            return redirect("/")
        elif status == "not_found":
            flash("subreddit does not exist.")
            return redirect("/")
        elif status == "error":
            flash("subreddit processing error.")
            return redirect("/")
        else:
            flash("network/misc. error, try again in a few seconds.")
            return redirect("/")
    else:          
        return render_template('index.html')
    
@app.route("/history.html")
def history():
    con=sqlite3.connect("history.db")
    cursor=con.cursor()
    cursor.execute("create table if not exists history (id integer primary key autoincrement, subreddit text, a_t_s real, a_c_s real, v_t_S real, v_c_s real, timestamp text)")
    q=cursor.execute("select * from history").fetchall()
    con.close()
    return render_template("history.html",views=q)

@app.route("/top_30.html")
def top_subreddits():
    return render_template("top_30.html",top=top_subreddits_30())

@app.route("/trends.html")
def trends():
    # Get subreddits that have more than 2 entries in history
    conn = sqlite3.connect("history.db")
    conn.row_factory = sqlite3.Row  # allows dict-like row access
    c = conn.cursor()
    rows = c.execute("""
        SELECT subreddit
        FROM history
        GROUP BY subreddit
        HAVING COUNT(*) > 2
        ORDER BY subreddit
    """).fetchall()
    conn.close()

    subreddits = [row["subreddit"] for row in rows]

    return render_template("trends.html", subreddits=subreddits)


@app.route('/api/trends_data/<subreddit>')
def trends_data(subreddit):
    conn = sqlite3.connect('history.db')
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("""
        SELECT timestamp, a_t_s, a_c_s
        FROM history
        WHERE subreddit = ?
        ORDER BY timestamp ASC
    """, (subreddit,))
    data = c.fetchall()
    conn.close()

    return jsonify({
        "dates": [str(row[0]) for row in data],
        "title_scores": [row[1] for row in data],
        "comment_scores": [row[2] for row in data]
    })

@app.route("/export_history")
def export_history():
    import csv
    from io import StringIO
    conn = sqlite3.connect('history.db')
    c = conn.cursor()
    output = StringIO()
    writer = csv.writer(output)

    # Column headers
    writer.writerow(["Timestamp", "Subreddit", "Avg_Title_Sentiment", "Avg_Comment_Sentiment", "Title_Variance", "Comment_ Variance"])
    
    # Fetch data
    rows = c.execute("SELECT timestamp, subreddit, a_t_s, a_c_s, v_t_s, v_c_s FROM history").fetchall()
    for row in rows:
        writer.writerow(row)

    output.seek(0)
    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment;filename=history.csv"}
    )