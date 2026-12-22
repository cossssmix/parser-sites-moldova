from parser_sites_moldova.config import SHOP_BY_ID
from parser_sites_moldova.models import SearchQuery
from parser_sites_moldova.platforms.smart import SmartScraper


def test_parse_search_basic() -> None:
    html = '''
    <div class="custom_product_container">
      <div class="custom_product_image">
        <a href="https://www.smart.md/x"><img alt="Smart Laptop" src="img.jpg" /></a>
      </div>
      <span class="button-wishlist" data-price="1234"></span>
    </div>
    '''
    scraper = SmartScraper(SHOP_BY_ID["smart"])
    products = scraper.parse_search(html, SearchQuery(query="laptop"))
    assert len(products) == 1
    assert products[0].name == "Smart Laptop"
    assert float(products[0].price) == 1234.0