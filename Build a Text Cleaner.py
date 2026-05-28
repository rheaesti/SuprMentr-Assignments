import string

stopwords = ["is", "am", "are", "the", "and", "a", "an", "to", "of", "in"]

def clean_text(text):
    text = text.lower()

    text = text.translate(str.maketrans('', '', string.punctuation))
  
    words = text.split()
    filtered_words = [word for word in words if word not in stopwords]
    
    return " ".join(filtered_words)

sentence = "This is an Example! of Text Cleaning, and it works well."

cleaned = clean_text(sentence)

print("Original:", sentence)
print("Cleaned:", cleaned)