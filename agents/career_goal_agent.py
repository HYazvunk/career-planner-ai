from langchain.chat_models import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage 
import json 

# Kariyer planlama ajanı sınıfı
class CareerGoalAgent:
    """Kullanıcının hedef mesleği için kariyer yol haritası oluşturan ajan"""
    
    def __init__(self, model_name="gpt-4"):
        """CareerGoalAgent constructor
        
        Args:
            model_name (str): Kullanılacak OpenAI model adı
        """
        try:
            self.llm = ChatOpenAI(model_name=model_name, temperature=0.5)
        except Exception as e:
            raise Exception(f"Model başlatılamadı: {e}")
    
    def ask_career_goal(self, user_input):
        """Kullanıcıdan gelen hedef meslek bilgisine göre kariyer yol haritası oluşturma
        
        Args:
            user_input (str): Hedef meslek
            
        Returns:
            dict: Adımları içeren yol haritası
        """
        if not user_input or not user_input.strip():
            return {"hata": "Geçersiz meslek girişi"}
        
        try:
            messages = [
                SystemMessage(content=(
                    "Sen bir kariyer planlama asistanısın. Kullanıcı bir meslek söylediğinde, "
                    "bu mesleğe ulaşmak için adım adım bir yol haritası üret. "
                    "Sonuçları *sadece* aşağıdaki formatta JSON olarak döndür:\n\n"
                    "{\n  \"adimlar\": [\"...\", \"...\", ...]\n}"
                )),
                HumanMessage(content=f"Hedef mesleğim: {user_input}.")
            ]

            response = self.llm(messages)
            return self.parse_response(response.content)
        
        except Exception as e:
            return {"hata": f"API çağrısı başarısız: {str(e)}"}
    
    def parse_response(self, response_text):
        """Modelin döndürdüğü yanıtı JSON formatına dönüştürür
        
        Args:
            response_text (str): Model yanıtı
            
        Returns:
            dict: Parse edilmiş JSON yanıt
        """
        try:
            return json.loads(response_text)
        except json.JSONDecodeError:
            return {"hata": "Modelden gelen yanıt JSON formatında değil."}
        
