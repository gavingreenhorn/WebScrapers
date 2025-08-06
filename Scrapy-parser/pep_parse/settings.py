import os.path
from pathlib import Path


BASE_DIR = Path(__name__).absolute().parent
BOT_NAME = 'pep_parse'
RESULTS_DIR_NAME = 'results'
PEP_LIST_NAME = 'pep_%(time)s.csv'
RESULTS_DIR_PATH = BASE_DIR / BOT_NAME / RESULTS_DIR_NAME

NEWSPIDER_MODULE = 'pep_parse.spiders'
SPIDER_MODULES = [NEWSPIDER_MODULE]

STATUS_SUMMARY_NAME = 'status_summary_{now}.csv'

FEEDS = {
    os.path.join(RESULTS_DIR_PATH, PEP_LIST_NAME): {
        'format': 'csv',
        'fields': ['number', 'name', 'status'],
        'overwrite': True
    }
}
ROBOTSTXT_OBEY = True
ITEM_PIPELINES = {
    'pep_parse.pipelines.PepParsePipeline': 300,
}
