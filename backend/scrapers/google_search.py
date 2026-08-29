from ddgs import DDGS # type: ignore

def fetch_opportunities(query):
    results = []
    try:
        with DDGS() as ddgs:
            raw_results = list(ddgs.text(query, max_results=5))
            for item in raw_results:
                results.append({
                    'title': item.get('title'),
                    'link': item.get('href'),
                    'snippet': item.get('body')
                })
        return results
    except Exception as e:
        print(f"Error fetching data: {e}")
        return []

if __name__ == "__main__":
    query = "Software Engineering Internships Pakistan 2026"
    print(f"Searching for: '{query}'...\n")
    data = fetch_opportunities(query)
    
    if data:
        for idx, item in enumerate(data, 1):
            print(f"{idx}. {item['title']}")
            print(f"   URL: {item['link']}\n")
    else:
        print("No results found.")