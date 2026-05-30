import requests
from bs4 import BeautifulSoup
from datetime import datetime
from pprint import pprint
from requests.exceptions import ConnectionError, Timeout


base_url = 'https://fashion-studio.dicoding.dev'

def ambil_content(base_url, total_page= 50):
    page = []

    for i in range (1,total_page+1):
        try:
            if i == 1:
                url = base_url
            else:
                url = f'{base_url}/page{i}'


            response = requests.get(url, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, 'html.parser')

            page.append(soup)
        
        except Timeout:
            print(f"page {i} timeout")
            continue

        except ConnectionError:
            print(f"page {i} connection error")
            break

        except Exception as e:
            print(f"page{i} error: {str(e)}")
            continue

    return page

def extract_product (page, index = 0):
    identitas_produk = {}

    for soup in page: 
        product1 = soup.find_all('div', class_ = 'collection-card')

        # ambil data dari tiap soup yang sudah dipisah per div nya
        for product in product1:
                
                # mengambil waktu pengambilan data 
                extraction_time = datetime.now()
                # memberikan nilai default untuk yang missing produk
                rating = "N/A"
                warna = "N/A"
                size = "N/A"
                gender = "N/A"

                #membersihkan text dari bahasa HTML
                judul = product.find('h3', class_ = "product-title").text.strip()
                price = product.find('span', class_ = 'price')
                if price:
                    pr = price.text.strip()
                else: 
                    pr = "NOT FOUND"  # Kalau tidak ketemu

                all_p = product.find_all('p')
                for a in all_p:
                    if 'Rating' in a.text:
                        rating = a.text.strip()
                    elif 'Colors' in a.text:
                        warna = a.text.strip()
                    elif 'Size' in a.text:
                        size = a.text.strip()
                    elif "Gender" in a.text:
                        gender = a.text.strip()
                
                # Validasi agar tidak ada produk antah berantah yang masuk ke dalamnya
                if any([
                    'unknown' in judul.lower(), 
                    pr == "NOT FOUND",
                    rating == "N/A",
                    warna == "N/A",
                    size == "N/A",
                    gender == "N/A"
                    ]):
                        continue
                
                # memasukan data ke identitas produk
                identitas_produk[index] = {
                    "judul": judul,
                    'harga': pr,
                    'rating': rating,
                    'warna': warna,
                    'size': size,
                    'gender': gender,
                    'extraction_time': extraction_time
                }
    
                index += 1



    return identitas_produk


