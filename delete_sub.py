import sqlite3

subreddit_to_delete = "AITA"  

conn = sqlite3.connect("history.db")
c = conn.cursor()
c.execute("DELETE FROM history WHERE subreddit = ?", (subreddit_to_delete,))
conn.commit()
conn.close()

print(f"Deleted all entries for r/{subreddit_to_delete}.")