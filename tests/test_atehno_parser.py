from parser_sites_moldova.config import SHOP_BY_ID
from parser_sites_moldova.models import SearchQuery
from parser_sites_moldova.platforms.atehno import AtehnoScraper


def test_parse_search_basic() -> None:
    html = '''
    <div class="product_view_custom">
      <article class="product-item">
        <a class="img-wr" href="https://atehno.md/products/x"><img src="img.jpg" alt="" /></a>
        <span class="btn btn-cart" data-title="Atehno Laptop" data-item="1"></span>
        <span class="price clearfix"><ins><span class="amount">1234<span class="currency">лей </span></span></ins></span>
      </article>
    </div>
    '''
    scraper = AtehnoScraper(SHOP_BY_ID["atehno"])
    products = scraper.parse_search(html, SearchQuery(query="laptop"))
    assert len(products) == 1
    assert products[0].name == "Atehno Laptop"
    assert float(products[0].price) == 1234.0