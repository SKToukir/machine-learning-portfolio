from collections import Counter
import string

# Day 2 Variable and String
text = "Hello World"
print(len(text))
print(text.lower())
print(text.upper())
print(text.split())

# Day 3: Loops and Conditions

text = "I love python"

for word in text.split():
    if word.lower() == "python":
        print(f"Found {word}")


# Day 4: functions

def count_words(sentence):
    return len(sentence.split())

print(count_words("I love python"))

# Day 5: Mini text analyzer

def text_analyzer(sentence):
    print(sentence)
    print("Characters ",len(sentence))
    print("Words ",len(sentence.split()))
    print("Unique words:",len(set(sentence.split())))
    print("Uppercase text:",sentence.upper())

def common_words(sentence):
    split_it = sentence.split()
    common_ = Counter(split_it)
    most_occur = common_.most_common(1)
    print(most_occur)

def remove_punctuation(sentence):
    clear_text = sentence.translate(str.maketrans("","", string.punctuation))
    print(clear_text)

text = "I love python, I!"
text_analyzer(text)
common_words(text)
remove_punctuation(text)

