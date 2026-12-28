import cattrs

from vietlott.crawler.products.power535 import ProductPower535
from vietlott.crawler.products.power645 import ProductPower645
from vietlott.crawler.products.power655 import ProductPower655
from vietlott.crawler.requests_helper import config as requests_config
from vietlott.crawler.requests_helper.fetch import fetch_wrapper


def _crawl_one_page(product_cls):
    """
    Tu 12/2026 ket qua nam o trang HTML thuong (GET + ?page=N), khong con
    endpoint ajaxpro POST + JSON nua.
    """
    product = product_cls()
    fn_fetch = fetch_wrapper(
        product_cls.url,
        requests_config.html_headers,
        product_cls.org_params,
        cattrs.unstructure(product_cls.org_body),
        product.process_result,
        product.cookies,
        method="get",
        response_kind="text",
    )
    return fn_fetch([{"task_id": "1", "task_data": {"params": {}, "body": {"PageIndex": 0}}}])


def _assert_rows(resp, expect_numbers):
    assert len(resp) == 1, "some task fail"
    rows = resp[0]
    assert len(rows) > 0, "trang ket qua khong co dong nao"
    for row in rows:
        assert len(row["date"]) == 10, f"ngay sai dinh dang: {row['date']}"
        assert row["id"].isdigit(), f"ky quay sai dinh dang: {row['id']}"
        assert len(row["result"]) == expect_numbers, f"so luong so sai: {row}"


def test_power_655():
    _assert_rows(_crawl_one_page(ProductPower655), 7)  # 6 so + 1 so dac biet


def test_power_645():
    _assert_rows(_crawl_one_page(ProductPower645), 6)


def test_power_535():
    _assert_rows(_crawl_one_page(ProductPower535), 6)  # 5 so + 1 so dac biet
