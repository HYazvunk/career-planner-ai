"""
problem tanımı: Kariyer Planlayıcısı
    - insanlar kariyerleri ile ilgili nasıl bir yol izlemeleri greektigini sorabilecekler

araçlar ve teknolojiler
    - langchain, openai, duckduckgo (kurs makale video gibi kaynak önerileri)

plan/program
    - Hedef belirleme: 
        - kullanıcı terminalde meslek hedefini belirler
        - gpt buna uygun adımları json formatinda uretir
    - Yol haritası planlama
        - görevler haftalara bölünür
        - her hafta için net hedefler belirlenir
    - Kaynak önerisi
        - kullanıcı terminal uzerinde istedigi konuyu yazar
        - sistem web üzerinden önerileri getirir (video, kurs ...)
    - Gelişim takibi 
        - kullanıcıdan ilerleme bilgisi alınır ve hafızada görev başarı durumu saklanır

install libraries: freeze

"""

from agents.career_goal_agent import CareerGoalAgent
from agents.task_scheduler_agent import TaskSchedulerAgent
from tools.suggestion_tool import SuggestionTool
from memory.user_memory import UserMemory
from dotenv import load_dotenv
import json
import sys

load_dotenv()

def main():
    """Ana program akışı"""
    print("=" * 50)
    print("Kariyer Planlayıcısı")
    print("=" * 50)

    try:
        user_memory = UserMemory()

        # Hedef belirleme
        goal = input("\nHedef mesleğiniz nedir? ")
        if not goal.strip():
            print("Hata: Lütfen bir meslek girin.")
            return
        
        user_memory.update_goal(goal)

        # Yol haritası oluştur
        print("\nYol haritası oluşturuluyor...")
        goal_agent = CareerGoalAgent()
        roadmap = goal_agent.ask_career_goal(goal)

        if "hata" in roadmap:
            print(f"Hata: {roadmap['hata']}")
            return

        print("\n" + "="*50)
        print("Yol Haritanız:")
        print("="*50)
        print(json.dumps(roadmap, indent=2, ensure_ascii=False))

        # Zamanlama yapalım
        num_week = 4
        scheduler = TaskSchedulerAgent(weeks=num_week)
        schedule = scheduler.create_schedule(roadmap)
        scheduler.save_schedule(schedule)

        print(f"\n{num_week} Haftalık Plan:")
        print("="*50)
        print(json.dumps(schedule, indent=2, ensure_ascii=False))

        # Kaynak önerisi
        print("\n" + "="*50)
        topic = input("\nKaynak önerisi için bir konu girin (boş bırakabilirsiniz): ")
        
        if topic.strip():
            print("\nKaynaklar aranıyor...")
            suggestor = SuggestionTool()
            results = suggestor.search_resources(topic)
            
            if results:
                print("\nKaynak Önerileri:")
                print("="*50)
                for i, r in enumerate(results, 1):
                    print(f"\n{i}. {r['title']}")
                    print(f"   Link: {r['link']}")
                    print(f"   Özet: {r['snippet']}")
            else:
                print("Kaynak bulunamadı.")
        
        print("\n" + "="*50)
        print("İşlem tamamlandı!")
        print("="*50)

    except KeyboardInterrupt:
        print("\n\nProgram kullanıcı tarafından durduruldu.")
        sys.exit(0)
    except Exception as e:
        print(f"\nBeklenmeyen bir hata oluştu: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()