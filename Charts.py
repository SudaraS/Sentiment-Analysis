import matplotlib.pyplot as plt
import numpy as np

# Example data
books = ["White Nights", "Notes from Underground", "How the steel was tempered", "Only One Year"]
positive_counts = [200, 138, 139, 14]
negative_counts = [112, 77, 79, 3]
neutral_counts = [53, 29, 30, 2]

bar_width = 0.25
x = np.arange(len(books))

# Use light colors for the bars
plt.bar(x - bar_width, positive_counts, bar_width, label='Positive', color='lightgreen')
plt.bar(x, negative_counts, bar_width, label='Negative', color='lightcoral')
plt.bar(x + bar_width, neutral_counts, bar_width, label='Neutral', color='lightskyblue')

# Labels, title, and legend
plt.xlabel("Books")
plt.ylabel("Sentiment Counts")
plt.title("Sentiment Analysis for Books")
plt.xticks(x, books)
plt.xticks(rotation=45)
plt.legend()

plt.tight_layout()
plt.show()
