from vietlott.crawler.products.power655 import ProductPower655
from vietlott.crawler.schema.requests import RequestPower535


class ProductPower535(ProductPower655):
    name = "power_535"
    # Vietlott goi san pham nay la "Lotto 5/35"
    url = "https://vietlott.vn/vi/san-pham/lotto-5-35/ket-qua.html"

    # du lieu da luu cua 535 khong co cot "page"
    has_page_field = False

    stored_data_dtype = {
        "date": str,
        "id": str,
        "result": "list",
        "process_time": str,
    }

    # Use RequestPower535 schema similar to 645/655 but adjusted for 5/35
    org_body = RequestPower535(
        ORenderInfo=ProductPower655.orender_info_default,
        Key="d0ea794f",
        GameDrawId="",
        ArrayNumbers=[["" for _ in range(35)] for _ in range(5)],  # 5 numbers from 1-35
        CheckMulti=False,
        PageIndex=0,
    )
