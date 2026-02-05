import datetime
import json
import os

# Takvim oluşturucu ajan sınıfı
class TaskSchedulerAgent:
    """Kariyer yol haritasını haftalık görevlere bölen ajan"""
    
    def __init__(self, weeks=4):
        """TaskSchedulerAgent constructor
        
        Args:
            weeks (int): Toplam hafta sayısı
        """
        self.weeks = max(1, weeks)  # En az 1 hafta

    def create_schedule(self, roadmap):
        """Verilen kariyer yol haritasına göre haftalık görev planı oluşturma
        
        Args:
            roadmap (dict): Adımları içeren yol haritası
            
        Returns:
            dict: Haftalara bölünmüş görev takvimi
        """
        today = datetime.date.today()
        schedule = {}

        steps = roadmap.get("adimlar", [])
        if not steps:
            return schedule

        for i, step in enumerate(steps):
            # Görevin atanacağı haftanın belirlenmesi
            week = i % self.weeks
            week_key = f"Hafta {week + 1}"
            
            start_date = today + datetime.timedelta(days=7 * week)

            if week_key not in schedule:
                schedule[week_key] = []

            schedule[week_key].append({
                "gorev": step,
                "baslangic": str(start_date),
                "tamamlandi": False
            })

        return schedule

    def save_schedule(self, schedule, filename="schedule.json"):
        """Takvimi JSON dosyasına kaydetme
        
        Args:
            schedule (dict): Görev takvimi
            filename (str): Kayıt dosyası adı
        """
        try:
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(schedule, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Takvim kaydedilemedi: {e}")