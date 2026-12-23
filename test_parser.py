from parser import parse_page

SAMPLE_HTML = """
<article class="product_pod">
  <h3><a title="Book A" href="catalogue/book-a.html">Book A</a></h3>
  <p class="price_color">£10.00</p>
</article>
<article class="product_pod">
  <h3><a title="Book B" href="catalogue/book-b.html">Book B</a></h3>
  <p class="price_color">£20.00</p>
</article>
"""


def test_parse_page_returns_two_items():
    items = parse_page(SAMPLE_HTML, "http://books.toscrape.com/")
    assert len(items) == 2
    assert items[0]["name"] == "Book A"
    assert items[0]["price"] == "£10.00"
    assert items[0]["link"].endswith("book-a.html")