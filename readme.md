# u/Snapshots

**u/Snapshots** is my final project for **CS50x**. It is a full-stack web application that analyzes the sentiment of any subreddit on Reddit, providing insight into the community’s prevailing mood and discussion tone over time.

The application integrates **Reddit’s API**, **natural language processing** via VADER (Valence Aware Dictionary and sEntiment Reasoner), and interactive data visualizations with Chart.js. By combining backend data analysis with a responsive frontend interface, the project demonstrates practical use of APIs, database storage, and frontend-backend integration.

---

## Project Overview

The primary goal of **u/Snapshots** is to allow users to enter any subreddit name and instantly receive a detailed sentiment profile. The application:

- Retrieves the latest popular posts and comments.
- Analyzes their sentiment scores using VADER, producing positive, negative, neutral, and compound values.
- Summarizes and visualizes sentiment trends, variance, and extremes (most positive/negative posts).
- Maintains a searchable history of past analyses and supports exporting results as CSV.

The result is a user-friendly tool that blends **data science**, **web development**, and **API consumption** into one cohesive project.

---

## How It Works

1. **User Input & Validation**  
   - On the homepage, users enter a subreddit name.  
   - The backend uses the Reddit API (via PRAW) to validate the subreddit’s existence and accessibility. Invalid or private subreddits trigger a user-friendly error message via Flask’s flash system.

2. **Data Fetching**  
   - Once validated, the app retrieves **up to 15 hot posts** from the subreddit.  
   - For each post, it fetches the **top 5 comments** by upvotes.  
   - This ensures a balance between performance and having enough data for meaningful sentiment analysis.

3. **Sentiment Analysis**  
   - Post titles and comments are processed separately using VADER.  
   - The analyzer returns four values for each text: positive, negative, neutral, and compound. The **compound score** (ranging from -1 to +1) is used for overall sentiment comparisons.  
   - Calculations performed:  
     - Average sentiment for post titles.  
     - Average sentiment for comments.  
     - Variance in each category (to capture polarization).  
     - Identification of most positive and most negative post titles.

4. **Data Storage**  
   - Results are stored in a **SQLite database** (`history.db`) with timestamps.  
   - Stored values include averages, variances, and subreddit names for trend tracking.

5. **Visualization**  
   - Chart.js is used to present the results:  
     - **Bar chart** comparing average title sentiment vs comment sentiment.  
     - **Horizontal bar chart** showing sentiment scores for individual post titles.  
     - **Line charts** for historical sentiment trends over time.

6. **Additional Features**  
   - **Top 30 Subreddits Page**: Lists the most popular subreddits with one-click sentiment analysis.  
   - **History Page**: Searchable and sortable table of past analyses using DataTables.js.  
   - **CSV Export**: Allows users to download their history for offline analysis.

---

## File Structure

### `app.py` — Flask Backend  
Handles routing, sentiment processing, database interaction, Reddit API calls, and data export. Key routes include:

- `/` : Homepage for input and analysis.  
- `/history.html` : Displays analysis history.  
- `/top_30.html` : Popular subreddit quick analysis.  
- `/trends.html` : Historical sentiment charts.  
- `/api/trends_data/<subreddit>` : API endpoint for trends.  
- `/export_history` : Downloads CSV of past results.

### `sentiment.py` — Sentiment Analysis Logic  
Implements VADER to calculate sentiment scores for each title and comment. Returns a dictionary containing:  
- Average title/comment sentiment.  
- Variance for titles/comments.  
- Most positive and most negative post titles.

### `data.py` — Reddit API Fetching  
- `fetch_data()` retrieves subreddit posts and comments via PRAW.  
- `top_subreddits_30()` returns a list of the top 30 most popular subreddits.

### **templates/** — Jinja2 HTML Templates  
- `layout.html`: Base layout and navigation bar, with flash message support.  
- `index.html`: Homepage form for subreddit analysis.  
- `results.html`: Displays analyzed data and visualizations.  
- `history.html`: Searchable history table.  
- `top_30.html`: Quick-analyze popular subreddits.  
- `trends.html`: Line charts showing sentiment changes over time.

### **static/js/**  
- `scripts.js`: Chart rendering and loading spinner logic.  
- `trends.js`: AJAX calls for retrieving and displaying trend data.

### **static/css/**  
Custom styles and Bootstrap overrides.

### `history.db`  
SQLite database storing historical sentiment data.

---

## Design Choices

- **VADER for Sentiment Analysis**  
  Chosen for its optimization with social media text and minimal setup compared to training custom ML models. It handles slang, emojis, and mixed sentiment effectively.

- **Flask + SQLite**  
  Flask’s simplicity made it ideal for integrating routes, API calls, and rendering templates. SQLite offers easy local storage without requiring additional database infrastructure.

- **Chart.js for Visualization**  
  Lightweight, responsive, and quick to integrate into a Flask/Jinja2 template structure.

- **Caching & API Rate Limits**  
  Storing results in SQLite avoids redundant Reddit API calls and supports historical trend tracking.

- **Performance vs Accuracy Trade-offs**  
  Limiting to 15 posts and 5 comments per post keeps analysis responsive while still producing meaningful results.

---

## Challenges

1. **Reddit API Rate Limits**  
   Required limiting data fetch size to avoid hitting limits. Api also took disproportionately more time to fetch data from higher sample sizes than 15 posts and 5 comments. After testing different values, I settled on a cap of 15 posts and 5 comments as it balanced depth and time concumption.

2. **Data Variance in Subreddits**  
   Some subreddits have highly polarized content; representing this meaningfully required variance calculations in addition to averages.

3. **Balancing Features & Complexity**  
   Deciding which advanced features (e.g., transformer-based models) to exclude for performance and maintainability.

4. **Graph Behaviour**    
    I ran into a challenge where long Reddit titles were making the chart unreadable. I solved it by preprocessing the labels,truncating them to 30 characters and appending ‘…’ so the graph remained clean while still giving enough context, hovering will let you see the full title.
---

## Future Improvements

- Support deeper comment analysis beyond top 5 comments.  
- Integration with more advanced NLP models like BERT for higher accuracy.  
- User accounts for personalized history tracking.  
- Real-time sentiment updates with WebSockets.  
- Enhanced mobile UX testing and optimization.

---

## How to Run Locally

1. Clone the repository.  
2. Set up environment variables for Reddit API credentials (`c_id`, `c_sec`, `user_ag`).  
3. Install dependencies:  
   pip install -r requirements.txt
4. Run the flask app:
    python app.py
5. Open localhost in a browser.

## Conclusion
u/Snapshots is both a technical and creative exploration of sentiment in online communities. It showcases the use of real-world APIs, natural language processing, and interactive data presentation within a full-stack application. Through this project, I reinforced my understanding of backend development, learned how to design meaningful data visualizations, and gained practical experience managing API constraints.