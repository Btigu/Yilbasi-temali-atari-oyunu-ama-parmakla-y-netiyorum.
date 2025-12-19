# 🚀 Galaxy Shooter AR (Hand Tracking Game)

🎮 **Galaxy Shooter AR**, OpenCV + MediaPipe + Pygame kullanılarak geliştirilmiş  
**Artırılmış Gerçeklik (AR)** tabanlı bir uzay shooter oyunudur.

Oyuncu, **işaret parmağını** kullanarak uzay gemisini kontrol eder.  
Silah, parmağın konumuna göre hareket eder ve otomatik olarak ateş eder.  
Canlı **kamera görüntüsü oyunun arka planıdır**, yani oyunun içindesin! 😎

---

## ✨ Özellikler

- 📸 **Canlı kamera arka planı (AR Mode)**
- 👆 **MediaPipe ile el & parmak takibi**
- 🔫 **Parmak ile silah kontrolü**
- 💥 **Otomatik lazer / mermi sistemi**
- 👾 **Yukarıdan gelen düşmanlar**
- 🌌 **Galaksi hissi veren yıldız efektleri**
- 🎯 **Gerçek zamanlı çarpışma algılama**
- 🪞 **Doğru senkron (ayna problemi çözülmüş)**

---

## 🛠️ Kullanılan Teknolojiler

- **Python 3.10**
- **OpenCV**
- **MediaPipe**
- **Pygame**
- **NumPy**

---

## 📦 Kurulum

### 1️⃣ Python Sürümü
Bu proje **Python 3.10 (64-bit)** ile test edilmiştir.

> ⚠️ Python 3.12+ önerilmez (pygame & mediapipe uyumsuzlukları)

---

### 2️⃣ Gerekli Kütüphaneler

```bash
pip install opencv-python mediapipe==0.10.9 pygame numpy
