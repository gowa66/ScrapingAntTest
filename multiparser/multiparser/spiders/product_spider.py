import scrapy
from multiparser.items import MultiparserItem


class ProductSpider(scrapy.Spider):
    name = 'product_spider'
    start_urls = ['https://books.toscrape.com/']
    base_url = 'https://books.toscrape.com/'

    def parse(self, response):
        product_links = response.xpath('//h3/a/@href').getall()
        for link in product_links:
            full_link = self.base_url + 'catalogue/' + link
            yield response.follow(full_link, callback=self.parse_product)

        next_page = response.xpath('//li[@class="next"]/a/@href').get()
        if next_page:
            next_page_url = self.base_url + 'catalogue/' + next_page.split('/')[-1]
            yield response.follow(next_page_url, callback=self.parse)

    def parse_product(self, response):
        item = MultiparserItem()
        item['url'] = response.url
        item['title'] = response.xpath('//h1/text()').get()
        item['price'] = response.xpath('//table[@class="table table-striped"]//tr[th[text()="Price (incl. tax)"]]/td/text()').get()
        availability = response.xpath('//table[@class="table table-striped"]//tr[th[text()="Availability"]]/td/text()').get()
        item['availability'] = availability.split('(')[0].strip()
        item['quantity'] = availability.split('(')[-1].strip().replace(')', '')
        yield item