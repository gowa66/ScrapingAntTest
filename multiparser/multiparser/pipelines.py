# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
# multiparser/pipelines.py

import sqlite3


class SaveToDBPipeline:

    def open_spider(self, spider):
        self.connection = sqlite3.connect("scrapy_data.db")
        self.cursor = self.connection.cursor()

    def close_spider(self, spider):
        self.connection.commit()
        self.connection.close()

    def process_item(self, item, spider):
        self.cursor.execute('''
            INSERT INTO parsed_data (url, title) VALUES (?, ?)
        ''', (item['url'], item['title']))
        return item