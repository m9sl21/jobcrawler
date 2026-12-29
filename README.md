# 图书信息采集与数据分析系统

基于 Python 开发的网页数据采集与分析项目，实现图书列表分页抓取、字段解析、数据清洗、CSV 存储和可视化分析。

## 项目简介

本项目使用 Requests 请求公开练习网站的图书列表页面，通过 BeautifulSoup 解析书名、价格、评分、库存状态和图书链接等字段。采集完成后，使用 Pandas 对数据进行缺失值处理、去重和格式统一，并使用 Matplotlib 生成价格分布与评分分布图表。

## 技术栈

- Python
- Requests
- BeautifulSoup
- Pandas
- Matplotlib
- Git / GitHub

## 主要功能

- 自动翻页抓取图书信息
- 解析书名、价格、评分、库存状态和图书链接
- 对缺失值和重复数据进行清洗
- 将采集结果保存为 CSV 文件
- 生成图书价格分布直方图
- 生成图书评分分布柱状图
- 设置随机请求延时、异常捕获和日志记录

## 项目结构

```text
job-crawler/
├── crawler.py          # 网页请求、解析、清洗和保存
├── analyze.py          # 数据分析与可视化
├── requirements.txt    # Python 依赖库
└── data/
    ├── books.csv       # 采集结果
    ├── price_distribution.png
    └── rating_distribution.png

