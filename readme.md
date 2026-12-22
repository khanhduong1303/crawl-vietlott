# Vietlot
auto crawl lottery data from [vietlott](https://vietlott.vn) daily, and predict tickets - it's a copy from [here](https://github.com/vietvudanh/vietlott-data)
## Predictions (just for testing, not a financial advice)
### random 10 tickets of power 6/55

strategy 1:
| date       | result                   | predicted                |
|:-----------|:-------------------------|:-------------------------|
| 2023-04-25 | [6, 10, 19, 23, 25, 28]  | [10, 45, 6, 23, 25, 9]   |
| 2020-12-15 | [10, 11, 13, 35, 38, 49] | [45, 38, 14, 13, 35, 11] |

strategy 2:
|   # | Tickets                  |
|----:|:-------------------------|
|   1 | [12, 13, 30, 38, 40, 47] |
|   2 | [13, 17, 20, 27, 36, 54] |

strategy 3:
|   # | Tickets                  |
|----:|:-------------------------|
|   1 | [5, 20, 32, 43, 48, 53]  |
|   2 | [13, 19, 24, 42, 49, 53] |
|   3 | [14, 21, 28, 32, 50, 53] |
|   4 | [24, 39, 43, 47, 51, 53] |
|   5 | [4, 21, 25, 29, 39, 52]  |
|   6 | [3, 9, 31, 44, 50, 53]   |
|   7 | [9, 16, 24, 47, 51, 54]  |
|   8 | [4, 20, 25, 35, 50, 54]  |
|   9 | [3, 16, 25, 29, 37, 51]  |
|  10 | [7, 13, 25, 30, 46, 51]  |

## top 20 details power 6/55
| date       |    id | result                   |
|:-----------|------:|:-------------------------|
| 2026-12-22 | 01440 | [5, 18, 19, 21, 44, 45]  |
| 2026-12-19 | 01439 | [2, 6, 9, 10, 27, 51]    |
| 2026-12-17 | 01438 | [14, 23, 39, 44, 53, 55] |
| 2026-12-15 | 01437 | [4, 7, 12, 20, 34, 40]   |
| 2026-12-12 | 01436 | [3, 17, 39, 41, 42, 43]  |
| 2026-12-10 | 01435 | [3, 16, 37, 41, 43, 54]  |
| 2026-12-08 | 01434 | [2, 3, 5, 15, 34, 44]    |
| 2026-12-05 | 01433 | [8, 11, 17, 21, 25, 50]  |
| 2026-12-03 | 01432 | [2, 8, 9, 11, 28, 37]    |
| 2026-12-01 | 01431 | [13, 16, 38, 40, 49, 52] |
| 2026-11-28 | 01430 | [4, 27, 37, 39, 42, 49]  |
| 2026-11-26 | 01429 | [14, 18, 24, 28, 34, 55] |
| 2026-11-24 | 01428 | [36, 40, 43, 46, 50, 55] |
| 2026-11-21 | 01427 | [7, 29, 44, 45, 50, 54]  |
| 2026-11-19 | 01426 | [3, 13, 21, 23, 38, 43]  |
| 2026-11-17 | 01425 | [6, 20, 36, 41, 49, 52]  |
| 2026-11-14 | 01424 | [5, 28, 36, 42, 45, 47]  |
| 2026-11-12 | 01423 | [17, 25, 33, 34, 35, 36] |
| 2026-11-10 | 01422 | [1, 2, 21, 38, 39, 51]   |
| 2026-11-07 | 01421 | [5, 19, 20, 26, 44, 53]  |

### random 10 tickets of power 6/45

strategy 1:
|   # | Tickets                  |
|----:|:-------------------------|
|   1 | [10, 22, 32, 37, 41, 43] |
|   2 | [8, 11, 12, 20, 25, 32]  |

strategy 2:
|   # | Tickets                  |
|----:|:-------------------------|
|   1 | [19, 23, 31, 34, 36, 40] |
|   2 | [5, 15, 24, 32, 40, 43]  |
|   3 | [3, 6, 10, 14, 25, 41]   |
|   4 | [5, 9, 33, 38, 41, 44]   |
|   5 | [23, 27, 33, 37, 40, 43] |
|   6 | [4, 26, 29, 38, 41, 44]  |
|   7 | [7, 10, 30, 35, 39, 43]  |
|   8 | [10, 15, 19, 34, 39, 43] |
|   9 | [6, 17, 31, 36, 39, 43]  |
|  10 | [4, 12, 25, 29, 32, 38]  |

## top 20 details power 6/45
| date       |    id | result                   |
|:-----------|------:|:-------------------------|
| 2026-12-20 | 01604 | [8, 13, 16, 33, 36, 43]  |
| 2026-12-18 | 01603 | [2, 10, 25, 29, 41, 44]  |
| 2026-12-16 | 01602 | [7, 14, 20, 33, 37, 38]  |
| 2026-12-13 | 01601 | [15, 29, 33, 37, 42, 43] |
| 2026-12-11 | 01600 | [3, 8, 9, 13, 15, 38]    |
| 2026-12-09 | 01599 | [20, 22, 30, 33, 34, 44] |
| 2026-12-06 | 01598 | [14, 26, 27, 29, 30, 39] |
| 2026-12-04 | 01597 | [13, 23, 30, 32, 33, 40] |
| 2026-12-02 | 01596 | [4, 15, 29, 36, 39, 40]  |
| 2026-11-29 | 01595 | [2, 15, 31, 36, 43, 44]  |
| 2026-11-27 | 01594 | [5, 23, 27, 35, 38, 45]  |
| 2026-11-25 | 01593 | [1, 13, 16, 23, 24, 38]  |
| 2026-11-22 | 01592 | [1, 13, 14, 18, 23, 39]  |
| 2026-11-20 | 01591 | [2, 10, 12, 28, 30, 32]  |
| 2026-11-18 | 01590 | [6, 18, 20, 27, 29, 32]  |
| 2026-11-15 | 01589 | [6, 22, 24, 26, 40, 44]  |
| 2026-11-13 | 01588 | [1, 7, 15, 19, 31, 33]   |
| 2026-11-11 | 01587 | [3, 11, 14, 23, 25, 43]  |
| 2026-11-08 | 01586 | [1, 2, 14, 20, 23, 36]   |
| 2026-11-06 | 01585 | [1, 10, 37, 38, 39, 45]  |

<!---
stats 6/55 all time - stats.to_markdown(index=False)
stats 6/55 -15d - stats_15d.to_markdown(index=False)
stats 6/55 -30d - stats_30d.to_markdown(index=False)
stats 6/55 -60d - stats_60d.to_markdown(index=False)
stats 6/55 -90d - stats_90d.to_markdown(index=False)
-->

# Install
 
## run locally

```shell
# add PATH C:\Users\win\.pyenv\pyenv-win\versions\3.11.4\Scripts\
$ pip install -r requirements.txt
$ python src/vietlott/cli/crawl.py power_655
$ python src/vietlott/cli/missing.py power_655
$ python src/render_readme.py
$ python src/vietlott/predictor/predictor.py
$ python src/vietlott/predictor/predictor2.py
```
 
## via pip

```shell
pip install -i https://test.pypi.org/simple/ vietlott-data==0.1.2
```

## cli
project provides two cli

### crawl
```shell
Usage: vietlott-crawl [OPTIONS] PRODUCT

  crawl a product with a given run date or from/to index page :param ctx:
  :param product: :param run_date: :param index_from: :param index_to:
  :return:

Options:
  --run-date TEXT
  --index_from INTEGER  page index from run since we crawl by pagination the
                        pages
  --index_to INTEGER    page index from run since we crawl by pagination the
                        pages
  --help                Show this message and exit.
```

### Backfill missing data

```shell
Usage: vietlott-missing [OPTIONS] PRODUCT

  detect_missing_data and run if needed :param ctx: context :param product:
  product to run :param limit: number of pages to run :return:

Options:
  --limit INTEGER
  --help           Show this message and exit.
```

