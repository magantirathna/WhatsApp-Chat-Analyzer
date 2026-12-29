import re
import numpy as np
from collections import Counter

with open("chat.txt", "r", encoding="utf-8") as file:
    chat_data = file.readlines()

daily_messages = Counter()
current_date = None

date_pattern = r'^##\s+(.+)$'
message_pattern = r'^\[\d{1,2}:\d{2}\s*(?:am|pm)\]'

for line in chat_data:
    line = line.strip()

    date_match = re.match(date_pattern, line)

    if date_match:
        current_date = date_match.group(1)
        continue

    if current_date and re.match(message_pattern, line, re.IGNORECASE):
        daily_messages[current_date] += 1

# Convert message counts into NumPy array
message_counts = np.array(list(daily_messages.values()))

print("\n===== NUMPY STATISTICAL ANALYSIS =====")

print("Total Messages:", np.sum(message_counts))
print("Average Messages Per Day:", round(np.mean(message_counts), 2))
print("Maximum Messages in a Day:", np.max(message_counts))
print("Minimum Messages in a Day:", np.min(message_counts))

dates = list(daily_messages.keys())

max_index = np.argmax(message_counts)
min_index = np.argmin(message_counts)

print("Most Active Date:", dates[max_index])
print("Least Active Date:", dates[min_index])