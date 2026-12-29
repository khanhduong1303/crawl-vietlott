# Vietlot
auto crawl lottery data from [vietlott](https://vietlott.vn) daily, and predict tickets - it's a copy from [here](https://github.com/vietvudanh/vietlott-data)
## Predictions (just for testing, not a financial advice)
### random 10 tickets of power 6/55

strategy 1:
| date       | result                  | predicted               |
|:-----------|:------------------------|:------------------------|
| 2024-02-01 | [2, 7, 10, 22, 32, 40]  | [2, 39, 40, 30, 32, 22] |
| 2022-10-15 | [8, 15, 16, 39, 45, 51] | [51, 45, 54, 8, 16, 39] |

strategy 2:
|   # | Tickets                |
|----:|:-----------------------|
|   1 | [1, 2, 7, 22, 23, 46]  |
|   2 | [1, 7, 11, 24, 29, 30] |

strategy 3:
|   # | Tickets                  |
|----:|:-------------------------|
|   1 | [11, 23, 31, 35, 50, 53] |
|   2 | [3, 13, 26, 32, 51, 54]  |
|   3 | [10, 26, 31, 41, 48, 53] |
|   4 | [4, 10, 20, 43, 50, 54]  |
|   5 | [4, 16, 21, 37, 43, 49]  |
|   6 | [22, 34, 38, 44, 49, 53] |
|   7 | [8, 16, 21, 26, 31, 47]  |
|   8 | [10, 15, 22, 36, 49, 52] |
|   9 | [3, 11, 38, 44, 47, 53]  |
|  10 | [3, 10, 22, 37, 48, 52]  |

## top 20 details power 6/55
| date       |    id | result                   |
|:-----------|------:|:-------------------------|
| 2026-12-29 | 01443 | [14, 17, 25, 44, 46, 49] |
| 2026-12-26 | 01442 | [7, 20, 21, 44, 45, 51]  |
| 2026-12-24 | 01441 | [4, 7, 14, 19, 21, 45]   |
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

### random 10 tickets of power 6/45

strategy 1:
|   # | Tickets                  |
|----:|:-------------------------|
|   1 | [19, 26, 30, 32, 36, 42] |
|   2 | [7, 11, 13, 16, 28, 30]  |

strategy 2:
|   # | Tickets                 |
|----:|:------------------------|
|   1 | [3, 9, 22, 24, 31, 41]  |
|   2 | [4, 20, 25, 35, 40, 43] |
|   3 | [5, 16, 26, 34, 40, 43] |
|   4 | [4, 20, 26, 29, 34, 39] |
|   5 | [4, 7, 25, 33, 40, 43]  |
|   6 | [2, 6, 19, 29, 38, 41]  |
|   7 | [2, 6, 23, 28, 37, 42]  |
|   8 | [3, 12, 31, 37, 41, 44] |
|   9 | [3, 6, 28, 31, 37, 41]  |
|  10 | [4, 14, 26, 35, 39, 43] |

## top 20 details power 6/45
| date       |    id | result                   |
|:-----------|------:|:-------------------------|
| 2026-12-27 | 01607 | [12, 17, 29, 31, 41, 42] |
| 2026-12-25 | 01606 | [8, 14, 17, 24, 27, 39]  |
| 2026-12-23 | 01605 | [1, 22, 23, 36, 39, 41]  |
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

