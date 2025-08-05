git clone https://github.com/gowa66/ScrapingAntTest.git
cd multiparser

python -m venv venv
source venv/bin/activate 

pip install -r requirements.txt
pip install scrapy

python
>>> from multiparser.models import create_table
>>> create_table()
>>> exit()

scrapy crawl product_spider
