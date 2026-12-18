# Vietlot
auto crawl lottery data from [vietlott](https://vietlott.vn) daily, and predict tickets - it's a copy from [here](https://github.com/vietvudanh/vietlott-data)
## Predictions (just for testing, not a financial advice)
### random 10 tickets of power 6/55

strategy 1:
| date       | result                   | predicted                |
|:-----------|:-------------------------|:-------------------------|
| 2024-07-20 | [12, 18, 32, 40, 51, 53] | [33, 12, 53, 18, 28, 51] |
| 2020-12-03 | [5, 19, 32, 41, 42, 45]  | [5, 17, 42, 7, 45, 41]   |

strategy 2:
|   # | Tickets                  |
|----:|:-------------------------|
|   1 | [2, 8, 23, 26, 42, 47]   |
|   2 | [22, 37, 38, 47, 51, 55] |

strategy 3:
|   # | Tickets                  |
|----:|:-------------------------|
|   1 | [5, 15, 22, 46, 51, 54]  |
|   2 | [15, 29, 37, 43, 51, 54] |
|   3 | [10, 14, 22, 25, 38, 43] |
|   4 | [12, 17, 22, 42, 47, 52] |
|   5 | [4, 15, 20, 41, 47, 50]  |
|   6 | [11, 15, 31, 37, 49, 52] |
|   7 | [4, 28, 32, 39, 42, 52]  |
|   8 | [4, 13, 16, 35, 47, 51]  |
|   9 | [18, 24, 37, 42, 45, 51] |
|  10 | [4, 9, 42, 47, 50, 53]   |

## top 20 details power 6/55
| date       |    id | result                   |
|:-----------|------:|:-------------------------|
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
| 2026-11-05 | 01420 | [6, 20, 34, 41, 49, 52]  |
| 2026-11-03 | 01419 | [10, 22, 31, 39, 43, 54] |

### random 10 tickets of power 6/45

strategy 1:
|   # | Tickets                  |
|----:|:-------------------------|
|   1 | [8, 24, 30, 33, 42, 45]  |
|   2 | [10, 22, 32, 37, 41, 43] |

strategy 2:
|   # | Tickets                  |
|----:|:-------------------------|
|   1 | [4, 9, 30, 35, 37, 43]   |
|   2 | [3, 11, 25, 29, 32, 40]  |
|   3 | [4, 21, 24, 27, 40, 44]  |
|   4 | [5, 12, 25, 29, 35, 42]  |
|   5 | [3, 8, 16, 25, 32, 36]   |
|   6 | [2, 11, 15, 34, 37, 43]  |
|   7 | [4, 25, 28, 36, 40, 44]  |
|   8 | [18, 24, 28, 32, 35, 37] |
|   9 | [4, 17, 27, 31, 35, 39]  |
|  10 | [5, 12, 25, 28, 32, 43]  |

## top 20 details power 6/45
| date       |    id | result                   |
|:-----------|------:|:-------------------------|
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
| 2026-11-04 | 01584 | [7, 14, 20, 30, 34, 40]  |
| 2026-11-01 | 01583 | [5, 9, 17, 18, 34, 36]   |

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

