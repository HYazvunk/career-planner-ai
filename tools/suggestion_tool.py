from langchain_community.tools import DuckDuckGoSearchResults
import json

# kaynak önerisi aracı - web üzerinden kurs, video, makale gibi kaynakları arar
class SuggestionTool:
    def __init__(self, max_results=5):
        self.search = DuckDuckGoSearchResults()
        self.max_results = max_results

    # verilen konuya göre web'den kaynak arama
    def search_resources(self, query):
        try:
            # DuckDuckGo ile arama yap
            search_query = f"{query} kurs video tutorial"
            results = self.search.run(search_query)
            
            # sonuçları parse et
            parsed_results = self._parse_results(results)
            return parsed_results[:self.max_results]
        
        except Exception as e:
            print(f"Arama sırasında hata oluştu: {e}")
            return []

    # arama sonuçlarını düzenli formata çevirme
    def _parse_results(self, raw_results):
        try:
            # DuckDuckGo sonuçları zaten liste formatında geliyor
            if isinstance(raw_results, str):
                results = eval(raw_results)
            else:
                results = raw_results

            parsed = []
            for item in results:
                if isinstance(item, dict):
                    parsed.append({
                        "title": item.get("title", "Başlık yok"),
                        "link": item.get("link", ""),
                        "snippet": item.get("snippet", "")
                    })
            
            return parsed
        except Exception as e:
            print(f"Sonuçlar parse edilirken hata: {e}")
            return []
