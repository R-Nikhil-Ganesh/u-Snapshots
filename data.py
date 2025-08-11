import os,praw, prawcore
from dotenv import load_dotenv

reddit = praw.Reddit(
    client_id = os.getenv("c_id"),
    client_secret = os.getenv("c_sec"),
    user_agent = os.getenv("user_ag")
)
def fetch_data(subreddit):
    data=[]

    load_dotenv()
    NUM_POSTS = 15
    NUM_COMMENTS_PER_POST = 5

    subreddit = reddit.subreddit(subreddit)
    for post in subreddit.hot(limit=NUM_POSTS):
        temp={}
        post.comments.replace_more(limit=0) 

        flat_comments = post.comments.list()
        most_up_c = sorted(flat_comments, key=lambda c: c.score, reverse=True)[:NUM_COMMENTS_PER_POST]
        temp["id"] = post.id
        temp["title"] = post.title
        temp["comments"] = [c.body for c in most_up_c]

        data.append(temp)
    return data

def top_subreddits_30():
    top_subreddits=[]
    for subreddit in reddit.subreddits.popular(limit=30):
        top_subreddits.append(subreddit.display_name)
    return top_subreddits