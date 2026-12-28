import math
import re
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from typing import Optional, List, Dict

import cattrs
import pandas as pd
from bs4 import BeautifulSoup
from loguru import logger

from vietlott.config.products import ProductConfig
from vietlott.crawler import collections_helper
from vietlott.crawler.products.base import BaseProduct
from vietlott.crawler.requests_helper import config as requests_config, fetch
from vietlott.crawler.schema.requests import RequestPower655, ORenderInfoCls


class ProductPower655(BaseProduct):
    name = "power_655"
    # 12/2026: Vietlott lam lai website, endpoint ajaxpro cu tra 404.
    # Ket qua gio nam o trang HTML thuong, phan trang bang ?page=N (1-based).
    url = "https://vietlott.vn/vi/san-pham/power-6-55/ket-qua.html"
    http_method = "get"
    has_page_field = True  # 535 khong luu cot "page"
    page_to_run = 1  # roll every 2 days

    stored_data_dtype = {
        "date": str,
        "id": str,
        "result": "list",
        "page": int,
        "process_time": str,
    }

    orender_info_default = ORenderInfoCls(
        SiteId="main.frontend.vi",
        SiteAlias="main.vi",
        UserSessionId="",
        SiteLang="en",
        IsPageDesign=False,
        ExtraParam1="",
        ExtraParam2="",
        ExtraParam3="",
        SiteURL="",
        WebPage=None,
        SiteName="Vietlott",
        OrgPageAlias=None,
        PageAlias=None,
        RefKey=None,
        FullPageAlias=None,
    )

    org_body = RequestPower655(
        ORenderInfo=orender_info_default,
        Key="23bbd667",
        GameDrawId="",
        ArrayNumbers=[["" for _ in range(18)] for _ in range(5)],
        CheckMulti=False,
        PageIndex=0,
    )
    org_params = {}

    product_config: Optional[ProductConfig] = None

    def __init__(self):
        super(ProductPower655, self).__init__()

    @staticmethod
    def parse_result_page(html: str, page_index: int, has_page_field: bool = True) -> List[Dict]:
        """
        Doc bang ket qua tren trang moi. Cau truc giong nhau o ca 3 san pham:

            <th scope="row"><span class="mg-kq__id">
                <span class="mg-kq__lbl">Ky QSMT: </span>#01442</span></th>
            <td>Thu 7, Ngay 26.12.2026</td>
            <td><span class="mg-ball">07</span>...<span class="mg-ball mg-ball--sp">46</span></td>

        So dac biet mang them class mg-ball--sp va luon dung cuoi, nen cu lay
        span.mg-ball theo thu tu DOM la ra dung thu tu da luu trong data/.
        """
        soup = BeautifulSoup(html, "lxml")
        data = []

        for tr in soup.select("table tr"):
            id_el = tr.select_one(".mg-kq__id")
            balls = tr.select("span.mg-ball")
            tds = tr.find_all("td")
            if id_el is None or not balls or not tds:
                continue  # dong tieu de

            label = id_el.select_one(".mg-kq__lbl")
            draw_id = id_el.get_text()
            if label is not None:
                draw_id = draw_id.replace(label.get_text(), "")
            draw_id = draw_id.strip().lstrip("#").strip()

            # ngay nam lan trong "Thu 7, Ngay 26.12.2026" hoac "Chu nhat, Ngay 27.12.2026  21h00"
            matched = re.search(r"(\d{1,2})\.(\d{1,2})\.(\d{4})", tds[0].get_text())
            if not draw_id or matched is None:
                continue

            row = {
                "date": datetime(
                    int(matched.group(3)), int(matched.group(2)), int(matched.group(1))
                ).strftime("%Y-%m-%d"),
                "id": draw_id,
                "result": [int(ball.get_text().strip()) for ball in balls],
            }
            if has_page_field:
                row["page"] = page_index
            row["process_time"] = datetime.now().isoformat()

            data.append(row)

        return data

    def process_result(self, params, body, res_text, task_data) -> List[Dict]:
        """
        :param res_text: HTML cua trang ket qua (truoc day la JSON cua ajaxpro)
        :return: list of dict data {date, id, result, page, process_time}
        """
        return self.parse_result_page(res_text, body.get("PageIndex", -1), self.has_page_field)

    def crawl(self, run_date_str: str, index_from: int = 0, index_to: int = 1):
        """
        spawn multiple worker to get data from vietlott
        each worker craw a list of dates

        crawl from [index_from, index_to)
        :param product_config:
        :param index_from: latest page we want to crawl, default = 0 (1 page)
        :param index_to: the earliest page we want to crawl, default = 1 (1 page)
            if null then using default index_to in product's config
        """
        if index_to is None:
            index_to = self.product_config.default_index_to

        if index_to == index_from:
            index_to += 1

        pool = ThreadPoolExecutor(self.product_config.num_thread)
        page_per_task = math.ceil((index_to - index_from) / self.product_config.num_thread)
        tasks = collections_helper.chunks_iter(
            [
                {
                    "task_id": i,
                    "task_data": {
                        # trang moi dung ?page=N, 1-based; PageIndex giu lai cho cot "page"
                        "params": {} if i == 0 else {"page": i + 1},
                        "body": {"PageIndex": i},
                        "run_date_str": run_date_str,
                    },
                }
                for i in range(index_from, index_to + 1)
            ],
            page_per_task,
        )

        logger.info(
            f"there are {index_to - index_from} pages, from {index_from}->{index_to}, {page_per_task} page per task"
        )
        fetch_fn = fetch.fetch_wrapper(
            self.url,
            requests_config.html_headers,
            self.org_params,
            cattrs.unstructure(self.org_body),
            self.process_result,
            self.cookies,
            method=self.http_method,
            response_kind="text",
        )

        fetch.reset_failures()
        results = pool.map(fetch_fn, tasks)

        # flatten results, as it is 3 level deep
        date_dict = defaultdict(list)
        for l1 in results:
            for l2 in l1:
                for row in l2:
                    date_dict[row["date"]].append(row)

        list_data = []
        for date, date_items in date_dict.items():
            list_data += date_items
        if len(list_data) == 0:
            # Phan biet 2 truong hop truoc gio bi gop lam mot:
            #   - khong co ky quay moi  -> binh thuong, 8 lan crawl/ngay ma tuan quay 3 lan
            #   - moi request deu fail  -> hong that, phai bao loi
            if fetch.get_failures():
                raise RuntimeError(
                    f"khong lay duoc du lieu nao, {len(fetch.get_failures())} task that bai: "
                    f"{fetch.get_failures()}"
                )
            logger.info("No results")
            return
        df_crawled = pd.DataFrame(list_data)
        logger.info(
            f'crawled data date: min={df_crawled["date"].min()}, max={df_crawled["date"].max()}'
            + f' id min={df_crawled["id"].min()}, max={df_crawled["id"].max()}'
            + f", records={len(df_crawled)}"
        )

        # store data
        current_data_count = 0
        if self.product_config.raw_path.exists():
            current_data = pd.read_json(self.product_config.raw_path, lines=True, dtype=self.stored_data_dtype)
            logger.info(
                f'current data date min={current_data["date"].min()}, max={current_data["date"].max()}'
                + f' id min={current_data["id"].min()}, max={current_data["id"].max()}'
                + f", records={len(current_data)}"
            )
            current_data_count = len(current_data)
            df_take = df_crawled[~df_crawled["id"].isin(current_data["id"])]
            df_final = pd.concat([current_data, df_take], axis="rows")
        else:
            df_final = df_crawled
        df_final = df_final.sort_values(by=["date", "id"])

        logger.info(
            f'final data min_date={df_final["date"].min()}, max_date={df_final["date"].max()}'
            + f", records={current_data_count}->{len(df_final)}, diff:{len(df_final)-current_data_count}"
        )
        df_final.to_json(self.product_config.raw_path.absolute(), orient="records", lines=True)
        logger.info(f"wrote to file {self.product_config.raw_path.absolute()}")

        # Lay duoc du lieu roi thi mot vai task hong KHONG lam job do: cac task sau
        # chi doc trang lich su, va proxy free von chap chon. Chi canh bao de con dau vet.
        # Truong hop that su hong (khong lay duoc gi) da duoc bat o nhanh "No results" tren.
        failures = fetch.get_failures()
        if failures:
            logger.warning(
                f"{len(failures)} task that bai: {failures}. Da ghi phan lay duoc; "
                f"chay missing.py de kiem tra ky quay bi thieu."
            )
