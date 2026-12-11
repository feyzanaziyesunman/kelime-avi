# Kelime Avı (Word Hunt)

Python ve `tkinter` kullanılarak geliştirilmiş, kelime kurma ve strateji odaklı bir masaüstü oyunudur. Amaç; sınırlı hamle ve harf değiştirme haklarıyla hedef puana ulaşmaktır.

## Özellikler
- **8 Harflik Dinamik Havuz:** Her hamlede kullanılan harfler havuzdan çıkarılır ve yerlerine ağırlıklı harf dağılımına göre yeni harfler eklenir.
- **Puanlama ve Bonus Sistemi:** Her harfin kendi puan değeri bulunur; 4 ve üzeri harfli kelimeler **+15 bonus puan** kazandırır.
- **Kelime Doğrulama:** Kelimenin en az 2 harfli olması, daha önce kullanılmamış olması, sözlükte yer alması ve harflerin havuzda yeterli sayıda bulunması kontrol edilir.
- **Akıllı İpucu (`olasi_kelime_bul`):** Mevcut harf havuzu ve daha önce kullanılmayan kelimeler üzerinden kurulabilecek geçerli ve yüksek puanlı bir kelime önerir.
- **Harf Değiştirme Hakkı ve Arayüz:** Koyu temalı `tkinter` arayüzü, hedef puan ilerleme çubuğu, tıklanabilir harf taşları ve sınırlı harf yenileme hakkı sunar.

## Çalıştırma
Ek bir dış kütüphane gerektirmez (Python standart kütüphanesindeki `tkinter` ve `random` modüllerini kullanır):

```bash
python kelime_avi.py
## Yapay Zeka Kullanımı

Bu projenin geliştirme sürecinde yapay zeka araçlarından yalnızca destek amaçlı yararlanılmıştır. Yapay zeka; alternatif yaklaşımlar değerlendirme, kodun belirli kısımlarını gözden geçirme/hata ayıklama ve dokümantasyon metinlerini düzenleme aşamalarında yardımcı olmuştur.

Oyunun temel kurgusu, kuralların uygulanması, test süreçleri ve son haline getirilmesi tarafımdan gerçekleştirilmiştir.
