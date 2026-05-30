"""
Unit tests untuk modul transform.
"""
import pytest
from utils.transform import (
    transform_harga,
    transform_rating,
    transform_warna,
    transform_gender,
    transform_size,
    transform_data
)


class TestTransformHarga:
    """Test fungsi transform_harga"""

    def test_transform_harga_valid(self):
        """Test harga valid dengan format USD"""
        result = transform_harga("30.91")
        assert result == 494560.0  # 30.91 * 16000

    def test_transform_harga_valid_100(self):
        """Test harga 100 USD"""
        result = transform_harga("100.00")
        assert result == 1600000.0  # 100 * 16000

    def test_transform_harga_invalid(self):
        """Test harga invalid/tidak ada format angka"""
        result = transform_harga("Price Unavailable")
        assert result is None

    def test_transform_harga_empty(self):
        """Test harga kosong"""
        result = transform_harga("")
        assert result is None


class TestTransformRating:
    """Test fungsi transform_rating"""

    def test_transform_rating_valid(self):
        """Test rating valid"""
        result = transform_rating("Rating: ⭐ 4.8 / 5")
        assert result == 4.8

    def test_transform_rating_valid_3(self):
        """Test rating 3.0"""
        result = transform_rating("Rating: ⭐ 3.0 / 5")
        assert result == 3.0

    def test_transform_rating_invalid(self):
        """Test rating invalid"""
        result = transform_rating("No Rating")
        assert result is None

    def test_transform_rating_empty(self):
        """Test rating kosong"""
        result = transform_rating("")
        assert result is None


class TestTransformWarna:
    """Test fungsi transform_warna (colors)"""

    def test_transform_warna_valid(self):
        """Test warna valid dengan format angka"""
        result = transform_warna("3 Colors")
        assert result == 3

    def test_transform_warna_single(self):
        """Test 1 warna"""
        result = transform_warna("1 Color")
        assert result == 1

    def test_transform_warna_invalid(self):
        """Test warna invalid"""
        result = transform_warna("No Colors")
        assert result is None

    def test_transform_warna_empty(self):
        """Test warna kosong"""
        result = transform_warna("")
        assert result is None


class TestTransformGender:
    """Test fungsi transform_gender"""

    def test_transform_gender_men(self):
        """Test gender Men"""
        result = transform_gender("Gender: Men")
        assert result == "Men"

    def test_transform_gender_women(self):
        """Test gender Women"""
        result = transform_gender("Gender: Women")
        assert result == "Women"

    def test_transform_gender_unisex(self):
        """Test gender Unisex"""
        result = transform_gender("Gender: Unisex")
        assert result == "Unisex"

    def test_transform_gender_invalid(self):
        """Test gender invalid"""
        result = transform_gender("")
        assert result is None


class TestTransformSize:
    """Test fungsi transform_size"""

    def test_transform_size_m(self):
        """Test ukuran M"""
        result = transform_size("Size: M")
        assert result == "M"

    def test_transform_size_l(self):
        """Test ukuran L"""
        result = transform_size("Size: L")
        assert result == "L"

    def test_transform_size_xl(self):
        """Test ukuran XL"""
        result = transform_size("Size: XL")
        assert result == "XL"

    def test_transform_size_xxl(self):
        """Test ukuran XXL"""
        result = transform_size("Size: XXL")
        assert result == "XXL"

    def test_transform_size_invalid(self):
        """Test ukuran invalid"""
        result = transform_size("")
        assert result is None


class TestTransformData:
    """Test fungsi transform_data lengkap"""

    def test_transform_data_valid_single(self):
        """Test transformasi 1 produk valid"""
        from datetime import datetime
        raw_data = {
            0: {
                'judul': 'T-shirt 1',
                'harga': '30.91',
                'rating': 'Rating: ⭐ 4.8 / 5',
                'warna': '3 Colors',
                'gender': 'Gender: Women',
                'size': 'Size: M',
                'extraction_time': datetime(2026, 5, 30, 10, 30, 45)
            }
        }
        result = transform_data(raw_data)

        assert len(result) == 1
        # result adalah dict, akses dengan index key
        assert result[0]['judul'] == 'T-shirt 1'
        assert result[0]['harga'] == 494560.0  # 30.91 * 16000
        assert result[0]['rating'] == 4.8
        assert result[0]['warna'] == 3
        assert result[0]['gender'] == 'Women'
        assert result[0]['size'] == 'M'

    def test_transform_data_multiple(self):
        """Test transformasi multiple produk valid"""
        from datetime import datetime
        raw_data = {
            0: {
                'judul': 'T-shirt 1',
                'harga': '30.91',
                'rating': 'Rating: ⭐ 4.8 / 5',
                'warna': '3 Colors',
                'gender': 'Gender: Women',
                'size': 'Size: M',
                'extraction_time': datetime(2026, 5, 30, 10, 30, 45)
            },
            1: {
                'judul': 'Pants 2',
                'harga': '50.00',
                'rating': 'Rating: ⭐ 4.2 / 5',
                'warna': '2 Colors',
                'gender': 'Gender: Men',
                'size': 'Size: L',
                'extraction_time': datetime(2026, 5, 30, 10, 30, 46)
            }
        }
        result = transform_data(raw_data)
        assert len(result) == 2
        assert result[0]['harga'] == 494560.0
        assert result[1]['harga'] == 800000.0


if __name__ == "__main__":
    pytest.main([__file__, '-v'])
