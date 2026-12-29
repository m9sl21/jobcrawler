# 招聘信息爬虫与数据分析系统

基于 Python 开发的招聘信息采集与分析工具，支持网页数据抓取、字段解析、数据清洗、去重存储和可视化分析。

## 项目简介

本项目通过 Requests 发起网络请求，使用 BeautifulSoup 解析网页结构，提取岗位名称、公司名称、工作地点、薪资范围、学历要求等信息，并将清洗后的数据保存至 CSV 或 SQLite 数据库。项目同时提供数据统计和图表展示功能。

## 技术栈

- Python
- Requests
- BeautifulSoup
- Pandas
- SQLite
- Matplotlib / Plotly
- logging
- Git

## 主要功能

- 按页面规则采集招聘信息
- 解析岗位名称、公司、地点、薪资、学历等字段
- 对薪资、地点等字段进行格式统一
- 去除重复数据和无效数据
- 将结果保存为 CSV、Excel 或 SQLite
- 记录请求失败、解析异常和运行日志
- 设置随机请求间隔和失败重试机制
- 对采集结果进行统计分析并生成图表

## 项目结构

```text
job-crawler/
├── crawler/
│   ├── config.py
│   ├── fetcher.py
│   ├── parser.py
│   ├── storage.py
│   ├── cleaner.py
│   └── logger.py
├── data/
├── output/
├── main.py
├── requirements.txt
└── README.md
