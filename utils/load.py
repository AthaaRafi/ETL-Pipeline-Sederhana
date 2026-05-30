import pandas as pd

def load_data(identitas_produk, filename='product.csv'):
    try:
        if not identitas_produk:
            raise ValueError
        #kita transpose biar mudah pembacaannya 
        df = pd.DataFrame(identitas_produk).T

        #reset index dan drop true berfungsi agar index bawaan bisa di reset dan tidak menjadi sebuah kolom baru
        df = df.reset_index(drop=True)

        #cari duplikat dan null 

        print(f'Total duplikat {df.duplicated().sum()}')

        print(f'Total null \n{df.isnull().sum()}')

        print(f'total invalid \n{df.isna().sum()}')

        #hapus duplikat dan null

        df = df.drop_duplicates()

        df = df.dropna()


        #simpan ke csv
        df.to_csv(filename,index=False)

        print(f"Data disimpan di {filename}")

        return df
    
    except Exception as e:
        print(f'Error {e}')
        return None