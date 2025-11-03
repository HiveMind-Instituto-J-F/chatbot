import feedparser
from datetime import datetime

# -------- Configurações --------
RSS_FEEDS = [
    "https://feeds.bbci.co.uk/news/business/rss.xml",
    "https://g1.globo.com/rss/g1/economia/",
    "https://economia.uol.com.br/ultimas/index.xml",
]

COMPANIES = ["Petrobras", "Vale", "Embraer", "Ambev", "Volkswagen", "Braskem"]
KEYWORDS = ["produção", "fábrica", "indústria", "manufatura", "produção industrial"]

# -------- Função para verificar se notícia combina --------
def matches(entry, companies, keywords):
    text = (entry.get("title", "") + " " + entry.get("summary", "")).lower()
    has_company = any(c.lower() in text for c in companies)
    has_keyword = any(k.lower() in text for k in keywords)
    return has_company and has_keyword

# -------- Função principal --------
def fetch_news():
    all_results = []
    print(" Buscando notícias sobre produção de empresas...\n")
    
    for feed_url in RSS_FEEDS:
        feed = feedparser.parse(feed_url)
        source = feed.feed.get("title", feed_url)
        print(f" Fonte: {source}")
        
        for entry in feed.entries:
            if matches(entry, COMPANIES, KEYWORDS):
                title = entry.get("title", "Sem título")
                link = entry.get("link", "")
                published = entry.get("published", "Data desconhecida")
                
                # mostra resultado no terminal
                print(f"Titulo: {title}")
                print(f"Link:    {link}")
                print(f"Publicado:    {published}\n")
                
                all_results.append({
                    "title": title,
                    "link": link,
                    "published": published,
                    "source": source
                })
    
    if not all_results:
        print(" Nenhuma notícia sobre produção encontrada.")
    else:
        print(f" Total de notícias encontradas: {len(all_results)}")

# -------- Executar --------
if __name__ == "__main__":
    fetch_news()
