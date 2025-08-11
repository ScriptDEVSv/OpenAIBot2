import requests
import xml.etree.ElementTree as ET

RSS_URLS = [
    "http://feeds.bbci.co.uk/news/rss.xml",
]

DATA_FILE = "fresh_data.txt"

FACTS_2025 = [
    "В 2025 году искусственный интеллект активно используется во всех сферах жизни.",
    "Климатические изменения продолжают влиять на глобальную политику и экономику.",
    "Технологии квантовых вычислений делают значительные прорывы в науке.",
    "Зеленая энергетика стала ключевым направлением развития экономики многих стран.",
    "Автономные электромобили массово выходят на дороги городов.",
]

def fetch_news_from_rss(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        root = ET.fromstring(response.content)
        items = root.findall(".//item")[:5]  # берем 5 последних новостей
        titles = [item.findtext("title", "Без заголовка") for item in items]
        return titles
    except Exception as e:
        print(f"Ошибка при получении новостей с {url}: {e}")
        return []

def update_fresh_data():
    print("Обновление свежих данных...")
    all_news = []
    for url in RSS_URLS:
        news = fetch_news_from_rss(url)
        all_news.extend(news)
    all_data = FACTS_2025 + all_news
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            for line in all_data:
                f.write(f"- {line}\n\n")
        print(f"Данные успешно сохранены в {DATA_FILE}")
    except Exception as e:
        print(f"Ошибка при сохранении файла: {e}")

if __name__ == "__main__":
    update_fresh_data()