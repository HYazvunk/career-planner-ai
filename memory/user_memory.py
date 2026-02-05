import json
import os

# Kullanıcının hedef ve ilerleme bilgilerini hafızada saklayan yapı
class UserMemory:
    """Kullanıcı hedefleri ve ilerleme verilerini yöneten sınıf"""

    def __init__(self, filepath="memory.json"):
        """UserMemory constructor
        
        Args:
            filepath (str): Hafıza dosyasının yolu
        """
        self.filepath = filepath
        self.memory = self.load_memory()

    def load_memory(self):
        """Hafıza dosyasını yükle
        
        Returns:
            dict: Hafıza verisi
        """
        if os.path.exists(self.filepath):
            try:
                with open(self.filepath, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception as e:
                print(f"Hafıza yüklenemedi: {e}")
                return {}
        return {}

    def save_memory(self):
        """Mevcut hafızayı dosyaya kaydet"""
        try:
            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump(self.memory, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Hafıza kaydedilemedi: {e}")

    def update_goal(self, goal):
        """Kullanıcının hedefini güncelle
        
        Args:
            goal (str): Hedef meslek
        """
        self.memory["goal"] = goal
        self.save_memory()

    def update_progress(self, week, progress):
        """Haftalık ilerleme bilgisini güncelle
        
        Args:
            week (str): Hafta numarası
            progress (any): İlerleme verisi
        """
        if "progress" not in self.memory:
            self.memory["progress"] = {}
        self.memory["progress"][week] = progress
        self.save_memory()

    def get_memory(self):
        """Hafıza verisini döndür
        
        Returns:
            dict: Tüm hafıza verisi
        """
        return self.memory