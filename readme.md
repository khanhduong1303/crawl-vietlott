# Vietlot
auto crawl lottery data from [vietlott](https://vietlott.vn) daily, and predict tickets - it's a copy from [here](https://github.com/vietvudanh/vietlott-data)
## Predictions (just for testing, not a financial advice)
### random 10 tickets of power 6/55

strategy 1:
| date       | result                   | predicted               |
|:-----------|:-------------------------|:------------------------|
| 2024-02-27 | [1, 4, 6, 8, 24, 35]     | [53, 8, 1, 30, 6, 24]   |
| 2023-12-16 | [13, 15, 21, 26, 34, 35] | [21, 35, 34, 13, 4, 15] |

strategy 2:
|   # | Tickets                |
|----:|:-----------------------|
|   1 | [1, 7, 11, 24, 29, 30] |
|   2 | [5, 9, 21, 31, 43, 53] |

strategy 3:
|   # | Tickets                  |
|----:|:-------------------------|
|   1 | [7, 25, 39, 41, 45, 49]  |
|   2 | [5, 23, 27, 41, 46, 51]  |
|   3 | [9, 23, 30, 35, 47, 50]  |
|   4 | [3, 7, 15, 45, 51, 53]   |
|   5 | [15, 33, 42, 47, 50, 52] |
|   6 | [4, 28, 33, 38, 42, 51]  |
|   7 | [8, 22, 30, 42, 46, 53]  |
|   8 | [12, 15, 40, 44, 49, 52] |
|   9 | [3, 9, 30, 36, 48, 53]   |
|  10 | [8, 12, 22, 30, 44, 51]  |

## top 20 details power 6/55
| date       |    id | result                   |
|:-----------|------:|:-------------------------|
| 2026-12-31 | 01444 | [9, 12, 23, 32, 51, 54]  |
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

### random 10 tickets of power 6/45

strategy 1:
|   # | Tickets                 |
|----:|:------------------------|
|   1 | [7, 11, 13, 16, 28, 30] |
|   2 | [2, 12, 14, 16, 38, 45] |

strategy 2:
|   # | Tickets                  |
|----:|:-------------------------|
|   1 | [18, 24, 29, 35, 40, 43] |
|   2 | [5, 12, 17, 20, 32, 44]  |
|   3 | [8, 14, 31, 36, 39, 42]  |
|   4 | [4, 13, 23, 28, 39, 43]  |
|   5 | [2, 6, 11, 21, 40, 44]   |
|   6 | [6, 9, 17, 34, 40, 43]   |
|   7 | [3, 7, 24, 28, 32, 40]   |
|   8 | [4, 10, 24, 36, 40, 43]  |
|   9 | [13, 21, 31, 37, 41, 44] |
|  10 | [11, 23, 28, 33, 37, 43] |

## top 20 details power 6/45
| date       |    id | result                   |
|:-----------|------:|:-------------------------|
| 2027-01-01 | 01609 | [1, 3, 8, 16, 19, 34]    |
| 2026-12-30 | 01608 | [5, 14, 29, 31, 33, 39]  |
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

