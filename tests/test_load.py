"""
Unit tests untuk modul load.
"""
import pytest
import os
import pandas as pd
from utils.load import load_data


class TestLoadData:
    """Test fungsi load_data"""

    def test_load_data_creates_csv_file(self, tmp_path):
        """Test load_data membuat file CSV"""
        data = {
            0: {
                'judul': 'T-shirt 1',
                'harga': 494560.0,
                'rating': 4.8,
                'warna': 3,
                'gender': 'Women',
                'size': 'M'
            }
        }
        
        filename = str(tmp_path / "test_output.csv")
        result = load_data(data, filename)

        assert os.path.exists(filename)
        assert isinstance(result, pd.DataFrame)

    def test_load_data_returns_dataframe(self, tmp_path):
        """Test load_data return tipe DataFrame"""
        data = {
            0: {
                'judul': 'T-shirt 1',
                'harga': 494560.0,
                'rating': 4.8,
                'warna': 3,
                'gender': 'Women',
                'size': 'M'
            }
        }
        
        filename = str(tmp_path / "test.csv")
        result = load_data(data, filename)
        
        assert isinstance(result, pd.DataFrame)
        assert len(result) == 1

    def test_load_data_has_required_columns(self, tmp_path):
        """Test DataFrame memiliki semua kolom yang required"""
        data = {
            0: {
                'judul': 'T-shirt 1',
                'harga': 494560.0,
                'rating': 4.8,
                'warna': 3,
                'gender': 'Women',
                'size': 'M'
            }
        }
        
        filename = str(tmp_path / "test.csv")
        result = load_data(data, filename)
        
        required_columns = ['judul', 'harga', 'rating', 'warna', 'gender', 'size']
        for col in required_columns:
            assert col in result.columns

    def test_load_data_removes_duplicates(self, tmp_path):
        """Test load_data menghapus duplikat"""
        data = {
            0: {
                'judul': 'T-shirt 1',
                'harga': 494560.0,
                'rating': 4.8,
                'warna': 3,
                'gender': 'Women',
                'size': 'M'
            },
            1: {
                'judul': 'T-shirt 1',  # Duplicate
                'harga': 494560.0,
                'rating': 4.8,
                'warna': 3,
                'gender': 'Women',
                'size': 'M'
            }
        }
        
        filename = str(tmp_path / "test_dup.csv")
        result = load_data(data, filename)
        
        # Setelah drop_duplicates, harus 1 row
        assert len(result) == 1

    def test_load_data_multiple_rows(self, tmp_path):
        """Test load_data dengan multiple rows"""
        data = {
            0: {
                'judul': 'T-shirt 1',
                'harga': 494560.0,
                'rating': 4.8,
                'warna': 3,
                'gender': 'Women',
                'size': 'M'
            },
            1: {
                'judul': 'Pants 2',
                'harga': 800000.0,
                'rating': 4.2,
                'warna': 2,
                'gender': 'Men',
                'size': 'L'
            }
        }
        
        filename = str(tmp_path / "test_multi.csv")
        result = load_data(data, filename)
        
        assert len(result) == 2
        assert result.loc[0, 'judul'] == 'T-shirt 1'
        assert result.loc[1, 'judul'] == 'Pants 2'

    def test_load_data_csv_content(self, tmp_path):
        """Test isi file CSV sesuai ekspektasi"""
        data = {
            0: {
                'judul': 'T-shirt 1',
                'harga': 494560.0,
                'rating': 4.8,
                'warna': 3,
                'gender': 'Women',
                'size': 'M'
            }
        }
        
        filename = str(tmp_path / "test_content.csv")
        load_data(data, filename)
        
        # Baca file CSV dan verifikasi isi
        df = pd.read_csv(filename)
        assert df.loc[0, 'judul'] == 'T-shirt 1'
        assert df.loc[0, 'harga'] == 494560.0
        assert df.loc[0, 'rating'] == 4.8
        assert df.loc[0, 'warna'] == 3
        assert df.loc[0, 'gender'] == 'Women'
        assert df.loc[0, 'size'] == 'M'


if __name__ == "__main__":
    pytest.main([__file__, '-v'])
