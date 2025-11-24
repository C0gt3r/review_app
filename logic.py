# logic.py

import re
import random


psychotype_keywords = {
    "независимый": ["быстро", "эффективн", "практичн", "организован", "удобно"],
    "гедонист": ["вкус", "наслажд", "восторг", "кайф", "праздник", "удовольств"],
    "эстет": ["атмосфер", "интерьер", "красиво", "стиль", "утончен"],
    "традиционалист": ["семья", "традиц", "знакомо", "как раньше", "дети"]
}

keywords = [
    'еда','сервис','обслуживание','официант','атмосфера','интерьер',
    'музыка','цена','меню','кофе','чай','десерт','пляж','дети','номер',
    'уборка','территория','завтрак','бар'
]

positive_words = {"хорош","класс","супер","отлично","понрав","прекрасно","люблю","вкусно"}
negative_words = {"плохо","ужас","разочар","гряз","неудоб","проблем","груб","не вкусно"}


def detect_psychotype(text):
    t = text.lower()
    scores = {k:0 for k in psychotype_keywords}
    for p, kws in psychotype_keywords.items():
        for kw in kws:
            if kw in t:
                scores[p]+=1
    best = max(scores, key=lambda x: scores[x])
    return best


def detect_sentiment(text, rating):
    if rating >= 4:
        return "positive"
    if rating <= 2:
        return "negative"
    return "neutral"


def extract_topics(text):
    t=text.lower()
    found=[k for k in keywords if k in t]
    return found[:3]


def generate_answer(psychotype, sentiment, topics):

    resp = {
        "независимый": {
            "positive":[ "Спасибо за отзыв! Рады, что Вы оценили {topic}." ],
            "negative":[ "Спасибо за замечание по {topic}. Исправим.", ],
            "neutral":[ "Спасибо за отзыв о {topic}." ]
        },
        "гедонист": {
            "positive":[ "Отлично! Рады, что Вам понравилось {topic}!" ],
            "negative":[ "Жаль, что {topic} не доставило удовольствия." ],
            "neutral":[ "Спасибо за мнение о {topic}!" ]
        },
        "эстет": {
            "positive":[ "Благодарим за оценку {topic}!" ],
            "negative":[ "Сожалеем о впечатлении от {topic}." ],
            "neutral":[ "Спасибо за внимание к деталям!" ]
        },
        "традиционалист": {
            "positive":[ "Спасибо за тёплые слова о {topic}!" ],
            "negative":[ "Просим прощения за {topic}." ],
            "neutral":[ "Спасибо за Ваш отзыв!" ]
        }
    }

    theme = topics[0] if topics else "у нас"
    template = random.choice(resp[psychotype][sentiment])
    return template.format(topic=theme)


def process_review(review_text, rating):

    sentiment = detect_sentiment(review_text, rating)
    psychotype = detect_psychotype(review_text)
    topics = extract_topics(review_text)
    answer = generate_answer(psychotype, sentiment, topics)

    return sentiment, psychotype, topics, answer
