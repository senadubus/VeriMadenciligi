from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time

def setup_driver():
    """Chrome WebDriver'ı kurar ve döndürür."""
    options = webdriver.ChromeOptions()
    # Başsız (headless) mod: Tarayıcıyı arka planda, görünmez çalıştırır.
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    # Bot algılama riskini azaltmak için User-Agent ekliyoruz
    options.add_argument(
        'user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36')

    # Otomatik WebDriver kurulumu
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    return driver


# *******************************************************************
# 2. Site Fonksiyonu A: MediaMarkt Veri Çekme
# *******************************************************************
def scrape_mediamarkt(driver, url):
    print(f"\n--- MediaMarkt ({url}) Çekiliyor ---")
    data = {}

    try:
        driver.get(url)

        # Cloudflare/Dinamik yüklemenin tamamlanması için bekleme (ÇOK ÖNEMLİ)
        # Burada, aradığımız product-title öğesinin yüklenmesini bekliyoruz.
        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.XPATH, "//p[@data-test='product-title']"))
        )

        # Tam yüklenmiş HTML içeriğini al
        soup = BeautifulSoup(driver.page_source, "html.parser")

        # Ürün Adını Çekme (data-test niteliğini kullanıyoruz)
        title_tag = soup.find('p', attrs={'data-test': 'product-title'})

        # Fiyatı Çekme (Fiyat etiketi farklı olabilir, bu MediaMarkt'a özel bir varsayım)
        # Ör: Fiyat etiketini içeren bir div arayalım
        price_tag = soup.find('div', attrs={'data-test': 'product-price-container'})

        data['site'] = 'MediaMarkt'
        data['urun_adi'] = title_tag.text.strip() if title_tag else 'Bulunamadı'
        data['fiyat'] = price_tag.text.strip() if price_tag else '0 TL'

        # Fiyat metnini temizleyip sadece rakam bırakma (ör: "19.999 TL" -> 19999.0)
        if data['fiyat'] != '0 TL':
            # Fiyat temizleme: boşlukları, TL'yi ve binlik ayıracı (nokta/virgül) kaldır
            temiz_fiyat = data['fiyat'].replace('.', '').replace(',', '.').replace('TL', '').strip()
            # Sonunda fiyatı float veya int'e çevir
            data['fiyat_sayisal'] = float(temiz_fiyat.split()[0])  # İlk kelimeyi alıp sayıya çevir

    except Exception as e:
        print(f"MediaMarkt çekimi sırasında hata: {e}")
        data['fiyat_sayisal'] = float('inf')  # Sonsuz fiyat atayarak karşılaştırmada en son kalmasını sağla

    return data


# *******************************************************************
# 3. Site Fonksiyonu B: Vatan Bilgisayar Veri Çekme (Örnek)
# *******************************************************************
def scrape_vatan(driver, url):
    print(f"\n--- Vatan Bilgisayar ({url}) Çekiliyor ---")
    data = {}

    # Vatan'ın URL'si ve XPath'leri MediaMarkt'tan tamamen farklı olacaktır.
    # Bu kısmı Vatan Bilgisayar sitesinin yapısına göre güncellemeyi unutmayın!
    # Örnek olarak, bir ürünü aradıktan sonraki sayfanın URL'sini kullanın.

    try:
        driver.get(url)
        time.sleep(5)  # Sayfanın yüklenmesi için statik bekleme

        soup = BeautifulSoup(driver.page_source, "html.parser")

        # Vatan'da ürün adını çeken CSS Selector veya class
        title_tag = soup.find('h1', class_='product-name')

        # Vatan'da fiyatı çeken class
        price_tag = soup.find('span', class_='product-price')

        data['site'] = 'Vatan Bilgisayar'
        data['urun_adi'] = title_tag.text.strip() if title_tag else 'Bulunamadı'
        data['fiyat'] = price_tag.text.strip() if price_tag else '0 TL'

        # Fiyatı temizleme
        if data['fiyat'] != '0 TL':
            temiz_fiyat = data['fiyat'].replace('.', '').replace(',', '.').replace('TL', '').strip()
            data['fiyat_sayisal'] = float(temiz_fiyat.split()[0])

    except Exception as e:
        print(f"Vatan çekimi sırasında hata: {e}")
        data['fiyat_sayisal'] = float('inf')  # Sonsuz fiyat

    return data


# *******************************************************************
# 4. Ana Program
# *******************************************************************
if __name__ == '__main__':
    # Karşılaştırılacak ürünün URL'leri (Bunlar örnek URL'lerdir, geçerli bir ürün sayfasına ayarlayın!)
    mediamarkt_url = "https://www.mediamarkt.com.tr/tr/product/_örnek-laptop-ürün-sayfası-1234567.html"
    vatan_url = "https://www.vatanbilgisayar.com/örnek-laptop-ürün-sayfası.html"

    driver = setup_driver()

    try:
        # A sitesinden veri çek
        mediamarkt_veri = scrape_mediamarkt(driver, mediamarkt_url)

        # Kötü niyetli görünmemek için siteler arasında bekliyoruz
        time.sleep(3)

        # B sitesinden veri çek
        vatan_veri = scrape_vatan(driver, vatan_url)

    finally:
        # Hata olsa bile tarayıcıyı kapatmayı unutmayın
        driver.quit()

    # ***************************************************************
    # 5. Karşılaştırma ve Sonuç
    # ***************************************************************

    tum_veriler = [mediamarkt_veri, vatan_veri]

    # Fiyatı sonsuz olmayan (bulunabilen) verileri filtrele
    gecerli_veriler = [d for d in tum_veriler if d['fiyat_sayisal'] != float('inf')]

    print("\n" + "=" * 40)
    print("           FİYAT KARŞILAŞTIRMA SONUCU")
    print("=" * 40)

    for veri in tum_veriler:
        print(f"Site: {veri['site']}")
        print(f"Ürün: {veri['urun_adi']}")
        print(f"Fiyat: {veri['fiyat']} ({veri['fiyat_sayisal']} TL)")
        print("-" * 20)

    if gecerli_veriler:
        # En ucuz fiyatı bul
        en_ucuz = min(gecerli_veriler, key=lambda x: x['fiyat_sayisal'])

        print(f"\n✨ EN UYGUN FİYAT: {en_ucuz['fiyat']}")
        print(f"✨ BULUNDUĞU SİTE: {en_ucuz['site']}")
    else:
        print("\nHiçbir siteden geçerli fiyat bilgisi alınamadı.")