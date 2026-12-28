from vietlott.crawler.products.power655 import ProductPower655
from vietlott.crawler.schema.requests import RequestPower655


class ProductPower645(ProductPower655):
    name = "power_645"
    # Vietlott goi san pham nay la "Mega 6/45"
    url = "https://vietlott.vn/vi/san-pham/mega-6-45/ket-qua.html"

    # don't know why ArrayNumbers in 645 needs to be len 6 instead of 5 like in 655
    org_body = RequestPower655(
        ORenderInfo=ProductPower655.orender_info_default,
        Key="7d861b77",  # DIFF
        GameDrawId="",
        ArrayNumbers=[["" for _ in range(18)] for _ in range(6)],  # DIFF
        CheckMulti=False,
        PageIndex=0,
    )
