import random
import json
from datetime import datetime, timedelta

# Existing lists
names = [
    "oliver smith", "yuki tanaka", "amara diop",
    "carlos rodriguez", "sarah johnson", "wei liu",
    "priya patel", "dmitri volkov", "fiona o'connell",
    "hassan ahmed"
]

domains = [
    "fastmail.xyz", "company.net", "my-inbox.org",
    "tech-solutions.io", "secure-post.com"
]

cities = [
    "rome", "nairobi", "bangkok",
    "lima", "vancouver", "prague",
    "istanbul", "mumbai", "melbourne", "buenos aires"
]

digits_words = ["zero","one","two","three","four","five","six","seven","eight","nine"]

templates = [
    "On {date}, my credit card number {card} was activated; contact me, {name}, via email at {email} or phone {phone}.",
    "Reach me by phone {phone} or email {email}. I live in {city} and was born on {date}.",
    "My billing card is {card}, registered under the name {name}. For inquiries, call {phone} or email {email}.",
    "The city of {city} is where I reside. My phone number is {phone} and my account was created on {date}.",
    "You can email me, {name}, anytime at {email}. My credit card number is {card}, active since {date}.",
    "Verify my details: phone {phone}, card {card}, email {email}, and membership began on {date}.",
    "I’m {name} from {city}, reachable at {phone} or at my spelled-out email {email}. Important date: {date}.",
    "My credit card number is {card}, and I was born on {date}. You can contact me by phone {phone} or email {email}.",
    "For documentation, use my email {email} and phone number {phone}. My card is {card}. Birthday recorded on {date}.",
    "Call {phone} to reach me, {name}. I live in {city}. My credit card {card} was issued on {date}.",
    "The email address {email} belongs to {name}, who lives in {city} and has phone number {phone}. Date registered: {date}.",
    "My credit card {card} has been valid since {date}. Contact me at {phone} or {email}.",
    "On {date}, I updated my phone number {phone} and credit card {card}. Please send emails to {email}.",
    "I reside in {city}, phone {phone}, name {name}. My card number is {card}, registered on {date}.",
    "Spelled out email {email} is best to reach me. I live in {city}, my card number is {card}, and I was born on {date}.",
    "My phone {phone} and email {email} have been active since {date}. I use credit card {card} and live in {city}.",
    "Name {name} here. My card number is {card}. Reach me at {phone} or {email}. Date of birth: {date}.",
    "Please call {phone} or write to {email}. I reside in {city} and my card number {card} was issued on {date}.",
    "This is {name} from {city}. My birthday is {date}. You can contact me at {phone} or {email}.",
    "The credit card {card} was activated on {date}. Reach me via email {email} or phone {phone}.",
    "If you need to verify, my phone is {phone}, email {email}, and my birthday is {date}. I live in {city}.",
    "Contact me by phone {phone} or email {email}. My card number is {card}, issued on {date}. Name: {name}.",
    "My city is {city}, and my membership began on {date}. Contact name {name} via email {email} or phone {phone}.",
    "On {date}, my credit card {card} was linked to my phone {phone} and email {email}. I live in {city}.",
    "You can reach me, {name}, at phone {phone} or email {email}. My card number {card} became active on {date}.",
    "My email {email}, phone {phone}, and address in {city} have been unchanged since {date}. Card number is {card}.",
    "Please send notifications to {email} or call {phone}. I am {name} living in {city}. Card number: {card}. Registered {date}.",
    "Birthdate {date}, name {name}, phone {phone}, email {email}, residing in {city}, card number {card}.",
    "Card {card} issued on {date} to {name}, who lives in {city}. Please contact me at {phone} or {email}.",
    "My contact details include phone {phone}, email {email}, card {card}, and birth date {date}. I live in {city}.",
    "You can reach me at {phone} or {email}. My card number is {card}, and I live in {city}. Birthday: {date}.",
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
for i in range(1, 501):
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

with open("dev_with_dates.jsonl", "w", encoding="utf-8") as f:
    for rec in records:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

print("Generated 500 examples with DATE entity included.")
