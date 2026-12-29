
import streamlit as st
import re
import numpy as np
import pandas as pd
from collections import Counter

st.set_page_config(
    page_title="WhatsApp Chat Analyzer",
    page_icon="💬",
    layout="wide"
)

st.title("💬 WhatsApp Chat Analyzer")
st.write("Analyze your WhatsApp group conversations")

# Read chat file
with open("chat.txt", "r", encoding="utf-8") as file:
    chat_data = file.readlines()

participants = Counter()
hours = Counter()
daily_messages = Counter()

current_date = None
total_messages = 0

date_pattern = r'^##\s+(.+)$'
time_pattern = r'^\[(\d{1,2}):(\d{2})\s*(am|pm)\]'
sender_pattern = r'^\[(\d{1,2}):(\d{2})\s*(am|pm)\]\s+\*\*(.+?):\*\*\s*(.*)$'

for line in chat_data:
    line = line.strip()

    date_match = re.match(date_pattern, line)

    if date_match:
        current_date = date_match.group(1)
        continue

    time_match = re.match(time_pattern, line, re.IGNORECASE)

    if time_match:
        total_messages += 1

        if current_date:
            daily_messages[current_date] += 1

        hour = int(time_match.group(1))
        period = time_match.group(3).lower()

        if period == "am":
            if hour == 12:
                hour = 0
        elif hour != 12:
            hour += 12

        hours[hour] += 1

        sender_match = re.match(
            sender_pattern, line, re.IGNORECASE
        )

        if sender_match:
            participants[sender_match.group(4)] += 1


# Hide phone numbers for privacy
def display_name(name):
    if re.search(r'\+?\d[\d\s-]{7,}', name):
        return "User " + str(list(participants.keys()).index(name) + 1)
    return name


# Dashboard metrics
st.subheader("📊 Group Statistics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Messages", total_messages)
col2.metric("Total Participants", len(participants))

if participants:
    col3.metric(
        "Most Active Member",
        display_name(participants.most_common(1)[0][0])
    )

st.divider()


# Participant Analysis
st.subheader("👥 Top 10 Active Participants")

if participants:
    top_users = [
        (display_name(name), count)
        for name, count in participants.most_common(10)
    ]

    df_users = pd.DataFrame(
        top_users,
        columns=["Participant", "Messages"]
    )

    st.bar_chart(
        df_users,
        x="Participant",
        y="Messages"
    )

st.divider()

# Word Analysis
st.subheader("📝 Most Used Words")

all_text = " ".join(chat_data).lower()

words = re.findall(r'\b[a-z]{3,}\b', all_text)

stop_words = {
    "the", "and", "for", "are", "you",
    "this", "that", "with", "was", "will",
    "have", "has", "from", "your", "please",
    "all", "complete", "dear", "forwarded",
    "https", "image", "new", "registration",
    "students", "com", "www", "http"
}

filtered_words = [
    word for word in words
    if word not in stop_words
]

word_counts = Counter(filtered_words)

if word_counts:
    word_data = pd.DataFrame(
        word_counts.most_common(10),
        columns=["Word", "Count"]
    )

    st.bar_chart(
        word_data,
        x="Word",
        y="Count"
    )

st.divider()
# Hourly Analysis
st.subheader("⏰ Hourly Activity")

hour_data = pd.DataFrame({
    "Hour": [f"{h:02d}:00" for h in range(24)],
    "Messages": [hours[h] for h in range(24)]
})

st.bar_chart(hour_data, x="Hour", y="Messages")

st.divider()


# Daily Analysis
st.subheader("📅 Daily Activity")

if daily_messages:
    df_daily = pd.DataFrame(
        list(daily_messages.items()),
        columns=["Date", "Messages"]
    )

    df_daily["Date"] = pd.to_datetime(
        df_daily["Date"],
        format="%d %B %Y"
    )

    df_daily = df_daily.sort_values("Date")

    st.line_chart(
        df_daily.set_index("Date")["Messages"]
    )

st.divider()


# NumPy Statistics
st.subheader("🔢 NumPy Statistics")

if daily_messages:
    counts = np.array(list(daily_messages.values()))

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Average Messages / Day",
        round(np.mean(counts), 2)
    )

    c2.metric(
        "Maximum Messages / Day",
        int(np.max(counts))
    )

    c3.metric(
        "Minimum Messages / Day",
        int(np.min(counts))
    )

st.success("WhatsApp Chat Analysis Completed!")
