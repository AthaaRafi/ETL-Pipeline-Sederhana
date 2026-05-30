import re

def transform_harga(text):
    #transform harga dan mengalikan dengan kurs rupiah
    try:
        harga = re.findall(r'\d+\.\d+', text)
        if harga:
            return float(harga[0]) * 16000
        else:
            raise ValueError
        
    except ValueError as e:
        print(f"Error: {e}")
        return None

    except Exception as e: 
        print(f'Error {e}')
        return None

    
def transform_rating(text):
    #transform rating
    try:
        rating = re.findall(r'\d+\.\d+', text)
        if rating:
            return float(rating[0]) 
        else:
            raise ValueError
    
    except ValueError as e:
        print(f"Error: {e}")
        return None

    except Exception as e: 
        print(f'Error {e}')
        return None

def transform_warna(text):
    try: 
        warna = re.findall(r'\d', text)
        if warna:
            return int(warna[0]) 
        else:
            raise ValueError
        
    except ValueError as e:
        print(f"Error: {e}")
        return None

    except Exception as e: 
        print(f'Error {e}')
        return None
    
def transform_gender(text):
    try:
        gender = re.findall(r'[A-Za-z]+', text)
        if gender:
            return str(gender[1]) 
        else:
            raise ValueError
    
    except ValueError as e:
        print(f"Error: {e}")
        return None

    except Exception as e: 
        print(f'Error {e}')
        return None
     
def transform_size(text):
    try:
        size = re.findall(r'[A-Z]+', text)
        if size:
            return str(size[1]) 
        else:
            raise ValueError
    
    except ValueError as e:
        print(f"Error: {e}")
        return None

    except Exception as e: 
        print(f'Error {e}')
        return None
    
def transform_extraction_time(dt):
    try:
        return dt.strftime('%Y-%m-%d %H:%M:%S')
    
    except Exception as e: 
        print(f'Error {e}')
        return None

def transform_data(identitas_produk):
    valid_products = {}
    for index, info in identitas_produk.items():
        info['harga'] = transform_harga(info['harga'])      
        info['rating'] = transform_rating(info['rating'])    
        info['warna'] = transform_warna(info['warna'])        
        info['size'] = transform_size(info['size'])          
        info['gender'] = transform_gender(info['gender']) 
        info['extraction_time'] =  transform_extraction_time(info['extraction_time'])  

        # Kalau masih ada yang none di skip
        if any(v is None for v in info.values()):
            continue 

        valid_products[index] = info
    
    return valid_products