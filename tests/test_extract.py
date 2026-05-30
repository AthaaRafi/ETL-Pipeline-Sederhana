"""
Unit tests untuk modul extract.
"""
import pytest
from utils.extract import ambil_content, extract_product


class TestAmbilContent:
    """Test fungsi ambil_content"""

    def test_ambil_content_returns_list(self):
        """Test ambil_content return tipe list"""
        # Note: Ini akan melakukan request HTTP asli (integration test)
        # Untuk unit test, gunakan mock (lihat test berikutnya)
        result = ambil_content('https://fashion-studio.dicoding.dev', 1)
        assert isinstance(result, list)
        assert len(result) > 0

    def test_ambil_content_returns_soup_objects(self):
        """Test ambil_content return BeautifulSoup objects"""
        result = ambil_content('https://fashion-studio.dicoding.dev', 1)
        assert len(result) == 1
        # Setiap item adalah BeautifulSoup object
        assert hasattr(result[0], 'find_all')


class TestExtractProduct:
    """Test fungsi extract_product"""

    def test_extract_product_returns_dict(self):
        """Test extract_product return tipe dict"""
        pages = ambil_content('https://fashion-studio.dicoding.dev', 1)
        result = extract_product(pages)
        assert isinstance(result, dict)

    def test_extract_product_has_required_fields(self):
        """Test setiap produk memiliki field yang required"""
        pages = ambil_content('https://fashion-studio.dicoding.dev', 1)
        result = extract_product(pages)
        
        if len(result) > 0:
            first_product = result[0]
            required_fields = ['judul', 'harga', 'rating', 'warna', 'size', 'gender']
            for field in required_fields:
                assert field in first_product

    def test_extract_product_no_unknown_products(self):
        """Test tidak ada produk dengan 'unknown' di title"""
        pages = ambil_content('https://fashion-studio.dicoding.dev', 1)
        result = extract_product(pages)
        
        for idx, product in result.items():
            assert 'unknown' not in product['judul'].lower()

    def test_extract_product_no_not_found_price(self):
        """Test tidak ada harga yang 'NOT FOUND'"""
        pages = ambil_content('https://fashion-studio.dicoding.dev', 1)
        result = extract_product(pages)
        
        for idx, product in result.items():
            assert product['harga'] != "NOT FOUND"

    def test_extract_product_count(self):
        """Test jumlah produk sesuai ekspektasi"""
        # Ambil 2 pages (perkiraan 20 produk per page)
        pages = ambil_content('https://fashion-studio.dicoding.dev', 2)
        result = extract_product(pages)
        # Seharusnya ada produk yang extracted (minimal ada 1)
        assert len(result) > 0


if __name__ == "__main__":
    pytest.main([__file__, '-v'])
