from parser_sites_moldova.models import SearchQuery
from parser_sites_moldova.platforms.maximum import MaximumScraper
from parser_sites_moldova.config import SHOP_BY_ID


def test_parse_search_empty() -> None:
    scraper = MaximumScraper(SHOP_BY_ID["maximum"])
    assert scraper.parse_search("<html></html>", SearchQuery(query="laptop")) == []


def test_parse_search_basic() -> None:
    html = '''
    <div class="js-content product__item  ">
      <div class="product__item__title" title="Laptop X"><a href="/ro/1/">Laptop X</a></div>
      <div class="product__item__price-current" title="Prețul actual"><span> 1234 </span><span class="product__item__price__currency">lei</span></div>
      <img class="lazy-load" data-src="https://img.example.com/x.jpg" />
    </div>
    '''
    scraper = MaximumScraper(SHOP_BY_ID["maximum"])
    products = scraper.parse_search(html, SearchQuery(query="laptop"))
    assert len(products) == 1
    assert products[0].name == "Laptop X"
    assert float(products[0].price) == 1234.0