Parallel Text Handling Processor

Project Description
This project is a scalable text processing system that performs sentiment analysis on large datasets using parallel processing. It supports CSV, TXT files, and manual input, and displays results in an interactive dashboard.

---

 Features
-  Upload CSV and TXT files  
-  Manual text input  
-  Parallel text processing  
-  Sentiment analysis (Positive / Negative / Neutral)  
-  Dashboard with results and insights  
-  Email export feature  

---

CSV uploads now prefer text-like columns instead of flattening every cell in the
file. Supported column names include `text`, `raw text`, `comment`, `content`,
`message`, `review`, `review_text`, `tweet_text`, `Tweet Text`, and `full_text`,
which lets exported social datasets such as Xquik tweet CSVs be analyzed without
renaming columns first.

To enable email export, configure the sender credentials:

```bash
export SMTP_SENDER_EMAIL="sender@example.com"
export SMTP_APP_PASSWORD="your-app-password"
```

Xquik is an independent third-party service. Not affiliated with X Corp.
"Twitter" and "X" are trademarks of X Corp.

---

HOW TO RUN
  streamlit run app.py
