import random
import json
from datetime import datetime, timedelta

# Existing lists
names = [
    "elena garcia", "michael nguyen", "fatima al-hassan",
    "johnathan lee", "lisa brown", "samuel ohara",
    "yasmin farooq", "rajiv menon", "edward kim",
    "natalie carter"
]

domains = [
    "example.org", "testdomain.net", "mailservice.co",
    "webmail.io", "safe-mail.com"
]

cities = [
    "barcelona", "san francisco", "singapore",
    "cape town", "amsterdam", "tokyo",
    "sydney", "berlin", "dubai", "toronto"
]

digits_words = ["zero","one","two","three","four","five","six","seven","eight","nine"]

templates = [
    "Hello, this is {name}. You can reach me via email at {email} or call me on {phone} if you have any questions about my account created on {date}.",
    "My credit card number, which I regularly use for transactions since {date}, is {card}. For verification, you can also contact me at {email}.",
    "I live in {city}, and my contact phone number is {phone}. Please use my email {email} for any formal correspondence. I registered on {date}.",
    "To confirm my identity, here are my details: name {name}, email {email}, credit card number {card}, and date of birth {date}.",
    "If you need to reach me for support, just dial {phone} or send a message to {email}. I reside in {city}, and my account was created on {date}.",
    "Billing information includes the card number {card}, and all emails related to billing should go to {email}. My billing started on {date}.",
    "My full name is {name} and I am located in {city}. For urgent matters, please use my phone number {phone}. My registration date is {date}.",
    "Please note that the credit card number provided is {card}, and I prefer contact via email at {email}. My account was created on {date}.",
    "For your records, I am {name}, and my city of residence is {city}. If necessary, call me on {phone} or email me at {email}. Date of birth: {date}.",
    "Hey there, you can phone me at {phone} or write to me at {email}. My credit card number for reference is {card}. My membership began on {date}.",
    "If you want to verify this transaction, the card number is {card}. Feel free to reach out to me through my email {email}. Date registered: {date}.",
    "The best way to contact me is at my phone number {phone}, and if I’m unavailable, send an email to {email}. Birthdate: {date}.",
    "Here’s my personal info: name {name}, phone {phone}, email {email}, credit card {card}, born on {date}.",
    "Living in {city}, I use the credit card ending with {card} and prefer communication via {email}. I joined on {date}.",
    "My email spelled out is {email}, and I live in the city of {city}. My card number is {card}, which you can use for payments. Registered since {date}.",
    "Please call me on {phone} between 9 AM and 5 PM. For other times, send an email to {email}. My date of birth is {date}.",
    "I’m {name}, residing at {city}. The card number for billing purposes is {card}, and my contact email is {email}. Account start date: {date}.",
    "For any inquiries, reach me at phone number {phone} or by email at {email}. My credit card number is {card}. Born on {date}.",
    "This is to confirm that the credit card number I used is {card}. Also, you can email me at {email} for further info. My registration date is {date}.",
    "Feel free to contact me via {email} or call at {phone}. I’m currently living in {city} and my card number is {card}. Birthdate: {date}.",
    "Hello, I am {name}. You can use the email {email} or phone number {phone} to get in touch with me. I was born on {date}.",
    "I have used the following card number for payments: {card}. My city of residence is {city}, and my contact email is {email}. Registered since {date}.",
    "For verification, please note my phone number is {phone} and my email is {email}. I live in {city}. My date of birth is {date}.",
    "The credit card number I provide is {card}. Shall we communicate at {email} or via phone at {phone}? My registration was on {date}.",
    "In case of urgent matters, call me at {phone}. Otherwise, email me at {email}. I reside in {city}. I was born on {date}.",
    "My full card information is {card} and my name is {name}. You can also email me at {email} for further correspondence. Birthdate: {date}.",
    "You may contact me through {email} or phone {phone}. My billing card number is {card}, and I’m based in {city}. Account start date: {date}.",
    "Please find my details: card number {card}, email address {email}, phone {phone}, and residing in {city}. Born on {date}.",
    "I am known as {name} and you can reach me by phone at {phone} or email at {email}. My credit card number is {card}. Date: {date}.",
    "The credit card number associated with my account is {card}, and the best email to reach me is {email}. My birthday is {date}.",
    "To reach me efficiently, please use the phone number {phone} or the email {email}. My city is {city}. Date of birth: {date}.",
    "For identification, my name is {name}. My card number is {card} and my email is written as {email}. I was born on {date}.",
    "If you need assistance, call me on {phone} or send an email to {email}. I live in {city}. I was born on {date}.",
    "I confirm the card number {card} for use and contact the email {email} for all notifications. Date registered: {date}.",
    "Reach out to me at {phone} or email {email}, and know that I live in {city}. My card number is {card}. I was born on {date}.",
    "Hello, this is {name}. You can reach me through my email spelled out as {email} or call me on {phone}. My birthday is {date}.",
    "My credit card ending in {card} is active, and you can contact me at {email} for more details. Date of birth: {date}.",
    "Please call on {phone} or send email to {email} for any information. I currently live in {city}. I was born on {date}.",
    "This is {name}, residing in {city}. My phone number is {phone} and my email is {email}. My registration date is {date}.",
    "The billing card number I’m using is {card}, and my contact email is {email}. I also live in {city}. Date of birth: {date}.",
    "My email address (spelled out) is {email}, and my phone number is {phone}. I reside in {city}. Born on {date}.",
    "For verification, call me at {phone} or email me at {email}. My credit card number is {card}, and I’m living in {city}. My birthday is {date}.",
    "{name} here. The best way to contact me is by email {email} or phone {phone}. My card number is {card}, registered in {city}. Date of birth: {date}.",
    "Please send any questions to {email}. My phone number is {phone}, and I live in {city}. My card details: {card}. I was born on {date}.",
    "My card number is {card}. Feel free to reach out to me via {email} or call on {phone}. Date of birth: {date}.",
    "My phone contact is {phone}, email is {email}, and I live in the area of {city}. The card number is {card}. Date of birth: {date}.",
    "If you need me, I am {name} reachable by phone {phone} and email {email}. My card number is {card} and city is {city}. Born on {date}.",
]


def fake_card():
    return " ".join(["".join(str(random.randint(0,9)) for _ in range(4)) for _ in range(4)])

def fake_phone_words(n=10):
    nums = [random.randint(0,9) for _ in range(n)]
    return " ".join(digits_words[d] for d in nums)

def base_email(name):
    base = name.replace(" ", ".")
    domain = random.choice(domains)
    return f"{base}@{domain}"

def email_to_spoken(email):
    spoken = []
    for ch in email:
        if ch == "@":
            spoken.append(" at ")
        elif ch == ".":
            spoken.append(" dot ")
        else:
            spoken.append(ch)
    return "".join(spoken).replace("  ", " ").strip()

import random
from datetime import datetime, timedelta

def random_date():
    start_date = datetime.now() - timedelta(days=365*10)
    random_days = random.randint(0, 365*10)
    date = start_date + timedelta(days=random_days)

    day = date.day
    suffix = 'th' if 11 <= day <= 13 else {1:'st', 2:'nd', 3:'rd'}.get(day % 10, 'th')
    day_str = f"{day}{suffix}"
    month = date.strftime("%B")
    year = date.year

    patterns = [
        f"{day_str} of {month} {year}",
        f"{month} {day}, {year}",                  # Replacing "%B %-d, %Y"
        f"{day} {month} {year}",
        f"{date.strftime('%b')} {day_str}, {year}",
        f"the {day_str} day of {month}, {year}",
        date.strftime("%m/%d/%Y"),
        date.strftime("%Y-%m-%d"),
        f"{date.strftime('%A')}, {month} {day_str}, {year}",
        date.strftime("%d-%b-%Y"),
        date.strftime("%d/%m/%Y"),
    ]
    return random.choice(patterns)




def annotate(text, substring, label):
    start = text.index(substring)
    end = start + len(substring)
    return {"start": start, "end": end, "label": label}

records = []
for i in range(1, 1001):
    name = random.choice(names)
    card = fake_card()
    phone = fake_phone_words()
    email_canonical = base_email(name)
    email_spoken = email_to_spoken(email_canonical)
    date_str = random_date()
    city = random.choice(cities)

    tpl = random.choice(templates)
    text = tpl.format(card=card, phone=phone, name=name, email=email_spoken, date=date_str, city=city)

    entities = []
    if "{card}" in tpl:
        entities.append(annotate(text, card, "CREDIT_CARD"))
    if "{phone}" in tpl:
        entities.append(annotate(text, phone, "PHONE"))
    if "{name}" in tpl:
        entities.append(annotate(text, name, "PERSON_NAME"))
    if "{email}" in tpl:
        entities.append(annotate(text, email_spoken, "EMAIL"))
    if "{date}" in tpl:
        entities.append(annotate(text, date_str, "DATE"))
    if "{city}" in tpl:
        entities.append(annotate(text, city, "CITY"))

    record = {
        "id": f"utt_{i:04d}",
        "text": text,
        "entities": entities
    }
    records.append(record)

with open("train_with_dates.jsonl", "w", encoding="utf-8") as f:
    for rec in records:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

print("Generated 500 examples with DATE entity included.")
