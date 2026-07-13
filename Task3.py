import pandas as pd

# 1. Sample dataset of customer reviews
reviews = [
    "I absolutely love this product! It works perfectly and saved me so much time.",
    "Decent product, does the job but the packaging was completely damaged.",
    "Horrible experience. The item broke within two days of casual use.",
    "It is okay, nothing special but works fine as a basic alternative.",
    "Fantastic customer service and high-quality build. Highly recommend!",
    "Wasted my money. Extremely disappointed with the performance."
]

# 2. Simple lexicon-based sentiment function
def analyze_sentiment(text):
    positive_words = ['love', 'perfectly', 'perfect', 'decent', 'fine', 'fantastic', 'high-quality', 'recommend']
    negative_words = ['damaged', 'horrible', 'broke', 'wasted', 'disappointed', 'bad', 'poor']
    
    score = 0
    words = text.lower().split()
    
    for word in words:
        # Clean basic punctuation
        word = word.strip(".,!?")
        if word in positive_words:
            score += 1
        elif word in negative_words:
            score -= 1
            
    if score > 0:
        return 'Positive'
    elif score < 0:
        return 'Negative'
    else:
        return 'Neutral'

# 3. Apply analysis and show results
df = pd.DataFrame({'Review': reviews})
df['Sentiment'] = df['Review'].apply(analyze_sentiment)

print("--- SENTIMENT ANALYSIS RESULTS ---")
print(df)

print("\n--- PUBLIC OPINION SUMMARY ---")
print(df['Sentiment'].value_counts())