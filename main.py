from utils.extract import ambil_content, extract_product
from utils.load import load_data
from utils.transform import transform_data

def main():
    try:
        #step 1 extract
        print("=== EXTRACT PHASE ===")
        pages = ambil_content('https://fashion-studio.dicoding.dev', 50)
        if not pages:
            raise RuntimeError

        produk = extract_product(pages)
        if not produk:
            raise RuntimeError

        #step 2 transform 
        print("=== TRANSFORM PHASE ===")
        transform_hasil = transform_data(produk)
        if not transform_hasil:
            raise RuntimeError       

        #step 3 load
        print("=== LOAD PHASE ===")
        df = load_data(transform_hasil, 'products.csv')
        if df is None:
            raise RuntimeError

        print("\n=== ETL PIPELINE COMPLETE ===")
    
    except RuntimeError as e:
        print(f"\n{e}")
        exit(1)
    
    except Exception as e:
        print(f'Eror {e}')
        exit(1)

if __name__ == '__main__':
    main()
