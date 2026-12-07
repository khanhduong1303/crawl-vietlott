# Vietlot
auto crawl lottery data from [vietlott](https://vietlott.vn) daily, and predict tickets - it's a copy from [here](https://github.com/vietvudanh/vietlott-data)
## Predictions (just for testing, not a financial advice)
### random 10 tickets of power 6/55

strategy 1:
| date       | result                   | predicted                |
|:-----------|:-------------------------|:-------------------------|
| 2026-08-08 | [5, 29, 33, 38, 40, 45]  | [5, 24, 45, 33, 29, 40]  |
| 2023-05-16 | [19, 24, 30, 34, 40, 44] | [54, 24, 34, 19, 30, 40] |
| 2020-08-20 | [14, 18, 28, 32, 33, 36] | [29, 14, 18, 28, 41, 32] |

strategy 2:
|   # | Tickets                 |
|----:|:------------------------|
|   1 | [7, 17, 29, 51, 52, 55] |
|   2 | [1, 11, 31, 43, 48, 54] |

strategy 3:
|   # | Tickets                  |
|----:|:-------------------------|
|   1 | [3, 10, 16, 42, 48, 51]  |
|   2 | [10, 23, 39, 46, 50, 53] |
|   3 | [4, 20, 25, 45, 49, 53]  |
|   4 | [19, 32, 39, 46, 50, 53] |
|   5 | [4, 10, 35, 44, 48, 53]  |
|   6 | [4, 8, 30, 36, 38, 51]   |
|   7 | [4, 9, 14, 19, 48, 52]   |
|   8 | [4, 16, 28, 42, 50, 53]  |
|   9 | [4, 24, 31, 36, 42, 52]  |
|  10 | [4, 9, 21, 33, 38, 49]   |

## top 20 details power 6/55
| date       |    id | result                   |
|:-----------|------:|:-------------------------|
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
| 2026-11-05 | 01420 | [6, 20, 34, 41, 49, 52]  |
| 2026-11-03 | 01419 | [10, 22, 31, 39, 43, 54] |
| 2026-10-31 | 01418 | [12, 18, 22, 26, 28, 55] |
| 2026-10-29 | 01417 | [9, 29, 33, 38, 45, 46]  |
| 2026-10-27 | 01416 | [9, 18, 27, 28, 31, 35]  |
| 2026-10-24 | 01415 | [6, 7, 18, 41, 44, 50]   |
| 2026-10-22 | 01414 | [14, 19, 24, 31, 34, 42] |

### random 10 tickets of power 6/45

strategy 1:
|   # | Tickets                  |
|----:|:-------------------------|
|   1 | [4, 9, 19, 20, 30, 42]   |
|   2 | [10, 12, 15, 17, 24, 33] |

strategy 2:
|   # | Tickets                  |
|----:|:-------------------------|
|   1 | [6, 16, 25, 28, 36, 43]  |
|   2 | [5, 15, 26, 29, 37, 43]  |
|   3 | [4, 17, 24, 28, 32, 41]  |
|   4 | [4, 25, 29, 37, 40, 44]  |
|   5 | [4, 13, 30, 33, 40, 43]  |
|   6 | [10, 14, 25, 31, 41, 44] |
|   7 | [5, 9, 13, 35, 40, 43]   |
|   8 | [4, 12, 16, 21, 40, 43]  |
|   9 | [3, 11, 24, 29, 33, 43]  |
|  10 | [4, 8, 17, 23, 33, 43]   |

## top 20 details power 6/45
| date       |    id | result                   |
|:-----------|------:|:-------------------------|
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
| 2026-11-04 | 01584 | [7, 14, 20, 30, 34, 40]  |
| 2026-11-01 | 01583 | [5, 9, 17, 18, 34, 36]   |
| 2026-10-30 | 01582 | [7, 21, 22, 40, 41, 45]  |
| 2026-10-28 | 01581 | [1, 9, 11, 28, 33, 42]   |
| 2026-10-25 | 01580 | [4, 13, 22, 25, 40, 41]  |
| 2026-10-23 | 01579 | [2, 5, 11, 22, 32, 40]   |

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

