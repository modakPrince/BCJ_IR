url = "https://news.abplive.com/news/india/abp-network-india-2047-youth-conclave-kiren-rijiju-rahul-gandhi-bjp-parliament-session-1822629?utm_source=newsshowcase&utm_medium=gnews&utm_campaign=CDAqDwgAKgcICjDa9eIDMJe_HDDgv-oE&utm_content=rundown"
import requests
from bs4 import BeautifulSoup
import time
visited_urls = set()
def crawl(url, depth=1):
    if depth == 0 or url in visited_urls:
        return
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            visited_urls.add(url)
            soup = BeautifulSoup(response.text, "html.parser")
            title = soup.title.string if soup.title else "No title"
            paragraph = soup.find("p")
            text = paragraph.get_text() if paragraph else "No paragraph found"
            print("Indexing:", url)
            print("Title:", title)
            print("First Paragraph:", text)
            print("-" * 30)
            # Crawl only a few links
            links = soup.find_all("a", href=True)[:5]
            for link in links:
                new_url = link["href"]
                if new_url.startswith("http"):
                    time.sleep(1)
                    crawl(new_url, depth - 1)
    except Exception as e:
        print("Error crawling:", url)
        print(e)

import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from nltk.tag import pos_tag
from nltk.chunk import ne_chunk
from fuzzywuzzy import fuzz
nltk.download("punkt")
nltk.download("averaged_perceptron_tagger")
nltk.download("maxent_ne_chunker")
nltk.download("words")
nltk.download("stopwords")
nltk.download("punkt_tab")
nltk.download("averaged_perceptron_tagger_eng")
nltk.download("maxent_ne_chunker_tab")
def extractive_summarization(text, num_sentences=3):
    sentences = sent_tokenize(text)
    words = [
        word.lower()
        for sentence in sentences
        for word in word_tokenize(sentence)
        if word not in stopwords.words("english")
    ]
    word_freq = nltk.FreqDist(words)
    sentence_scores = {}
    for i, sentence in enumerate(sentences):
        sentence_scores[i] = sum(
            word_freq[word] for word in
            word_tokenize(sentence.lower()))
    summary_sentences = sorted(sentence_scores,
        key=sentence_scores.get, reverse=True)[
        :num_sentences
    ]
    summary = " ".join([sentences[i] for i in summary_sentences])
    return summary
def answer_question(question, text):
    sentences = sent_tokenize(text)
    
    best_score = 0
    best_answer = None
    for sentence in sentences:
        score = fuzz.token_set_ratio(question, sentence)
        if score > best_score:
            best_score = score
            best_answer = sentence
    
    # Lowered threshold from 80 to 40 for better matching
    return (
        f"{best_answer} (Match score: {best_score})"
        if best_score > 40
        else "Sorry, I couldn't find an answer to that question."
    )
def read_text_from_file(url):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            paragraphs = soup.find_all("p")
            text = " ".join([p.get_text() for p in paragraphs])
            return text
        else:
            return ""
    except Exception as e:
        print("Error reading text from URL:", url)
        print(e)
        return ""

text = read_text_from_file(url)

if text:
    print("=" * 50)
    print("Text extracted from URL")
    print("=" * 50)
    
    # Generate summary
    summary = extractive_summarization(text, num_sentences=3)
    print("\nSummary:")
    print(summary)
    
    # Answer questions
    questions = [
        "What is the India 2047 Youth Conclave?",
        "Who attended the event?",
        "What was discussed at the conclave?"
    ]
    print("\n" + "=" * 50)
    print("Question-Answer:")
    print("=" * 50)
    for question in questions:
        answer = answer_question(question, text)
        print(f"\nQuestion: {question}")
        print(f"Answer: {answer}")
else:
    print("Failed to extract text from the URL")



