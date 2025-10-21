import requests
from bs4 import BeautifulSoup


def veri_cekme_orn2():
    url = 'https://www.mediamarkt.com.tr/tr/category/bilgisayar-504925.html?marketplace=MediaMarkt&utm_content=nonbrand&utm_source=google&utm_medium=cpc&utm_campaign=tr|mm|rt|sea-other-search|performance|nsp|rt_search_generic_nsp_na_dsa-other-traffic-category|na|d2c|DSA|OSB0002KTQ&gclsrc=aw.ds&gad_source=1&gad_campaignid=19030120759&gclid=CjwKCAjwu9fHBhAWEiwAzGRC_0IASR8q9h_lbTa1IKjI04EgkaWNGGVRi-3FcLTfat9JNU9jZrySMhoCz5EQAvD_BwE'
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    page = requests.get(url, headers=headers)

    soup = BeautifulSoup(page.content, "html.parser")
    #print(soup.prettify())
    results = soup.find_all('p', attrs={'data-test': 'product-title'})
    print(results)


if __name__ == '__main__':
    veri_cekme_orn2()





    #burada class_ kullanmamızın nedeni pythonda class anahtar kelimesinin bir fonks var olması. python derleyici burada bir class oluşturulmak isteniyor,
    #gibi düşünüyor ama aslında no.
