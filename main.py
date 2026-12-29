import re
import numpy as np
import matplotlib.pyplot as plt
from collections import Counter

# Read WhatsApp chat file
with open("chat.txt", "r", encoding="utf-8") as file:
    chat_data = file.readlines()

participants = Counter()
words = Counter()
hours = Counter()
daily_messages = Counter()

current_date = None
total_messages = 0

date_pattern = r'^##\s+(.+)$'
time_pattern = r'^\[(\d{1,2}):(\d{2})\s*(am|pm)\]'
sender_pattern = r'^\[(\d{1,2}):(\d{2})\s*(am|pm)\]\s+\*\*(.+?):\*\*\s*(.*)$'

# Analyze chat data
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
        else:
            if hour != 12:
                hour += 12

        hours[hour] += 1

        sender_match = re.match(
            sender_pattern, line, re.IGNORECASE
        )

        if sender_match:

            sender = sender_match.group(4)
            message = sender_match.group(5)

            participants[sender] += 1

            message = re.sub(r'https?://\S+', '', message)
            message_words = re.findall(
                r'\b[a-zA-Z]{3,}\b',
                message.lower()
            )

            words.update(message_words)


# 1. Total Messages
print("\n===== WHATSAPP CHAT ANALYZER =====")

print("\n1. TOTAL MESSAGES")
print("Total Messages:", total_messages)


# 2. Participant Analysis
print("\n2. PARTICIPANT ANALYSIS")

print("Total Participants:", len(participants))

print("\nTop 10 Active Participants:")

for name, count in participants.most_common(10):
    print(name, ":", count)


# 3. Most Used Words
print("\n3. MOST USED WORDS")

for word, count in words.most_common(10):
    print(word, ":", count)


# 4. Hourly Activity
print("\n4. HOURLY ACTIVITY")

for hour in range(24):
    print(f"{hour:02d}:00 - {hours[hour]} messages")

if hours:
    busiest_hour = hours.most_common(1)[0]
    print("Busiest Hour:", busiest_hour[0])
    print("Messages:", busiest_hour[1])


# 5. Daily Activity
print("\n5. DAILY ACTIVITY")

for date, count in daily_messages.items():
    print(date, ":", count, "messages")

if daily_messages:
    busiest_day = daily_messages.most_common(1)[0]
    print("Most Active Date:", busiest_day[0])
    print("Messages:", busiest_day[1])


# 6. NumPy Statistical Analysis
print("\n6. NUMPY STATISTICS")

if daily_messages:

    message_counts = np.array(
        list(daily_messages.values())
    )

    print("Average Messages Per Day:",
          round(np.mean(message_counts), 2))

    print("Maximum Messages in a Day:",
          np.max(message_counts))

    print("Minimum Messages in a Day:",
          np.min(message_counts))


# 7. Hourly Graph
print("\n7. GENERATING GRAPHS")

plt.figure(figsize=(12, 6))

plt.bar(
    [f"{h:02d}:00" for h in range(24)],
    [hours[h] for h in range(24)]
)

plt.title("WhatsApp Group Activity by Hour")
plt.xlabel("Hour")
plt.ylabel("Number of Messages")
plt.xticks(rotation=45)
plt.tight_layout()


# 8. Daily Graph
dates = list(daily_messages.keys())
counts = list(daily_messages.values())

plt.figure(figsize=(14, 6))

plt.bar(range(len(dates)), counts)

plt.title("WhatsApp Group Activity by Date")
plt.xlabel("Date")
plt.ylabel("Number of Messages")

positions = range(0, len(dates), 7)

plt.xticks(
    positions,
    [dates[i] for i in positions],
    rotation=45,
    ha="right"
)

plt.tight_layout()


# 9. Participant Graph
top_participants = participants.most_common(10)

if top_participants:

    names = [item[0] for item in top_participants]
    counts = [item[1] for item in top_participants]

    plt.figure(figsize=(12, 6))

    plt.barh(names, counts)

    plt.title("Top 10 Active Participants")
    plt.xlabel("Number of Messages")
    plt.ylabel("Participants")

    plt.tight_layout()


plt.show()

print("\n===== ANALYSIS COMPLETED SUCCESSFULLY =====")