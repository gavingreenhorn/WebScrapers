import csv
from collections import Counter
from datetime import datetime

from .settings import RESULTS_DIR_PATH, STATUS_SUMMARY_NAME

CSV_HEADERS = ('Status', 'Count')


class PepParsePipeline:
    status_counter: Counter[str]

    def open_spider(self, spider):
        self.status_counter = Counter()

    def process_item(self, item, spider):
        self.status_counter[item['status']] += 1
        return item

    def close_spider(self, spider):
        self.status_counter['Total'] = sum(
            self.status_counter.values())
        file_name = STATUS_SUMMARY_NAME.format(now=datetime.utcnow())
        with open(
            RESULTS_DIR_PATH / file_name,
            mode='w',
            encoding='utf-8'
        ) as file:
            writer = csv.writer(
                file,
                dialect=csv.unix_dialect,
                quoting=csv.QUOTE_MINIMAL)
            writer.writerows([CSV_HEADERS, *self.status_counter.items()])
