import pytest
import shutil
import os
from pathlib import Path
from scrapy.crawler import CrawlerProcess

from pep_parse import pipelines

try:
    from pep_parse.spiders.pep import PepSpider
except ModuleNotFoundError:
    raise AssertionError('Could not find the project file')

try:
    import pep_parse  # noqa F401
except ModuleNotFoundError:
    raise AssertionError('Project not found')


@pytest.fixture(scope='session')
def temp_dir():
    file_path = Path(__file__).parent
    tmp_path = Path(os.path.relpath(file_path / '_tmp'))
    tmp_path.mkdir(exist_ok=True)
    yield tmp_path
    shutil.rmtree(tmp_path, ignore_errors=True)


@pytest.fixture(scope='session')
def base_dir(temp_dir):
    mock_base_dir = temp_dir / 'pep_parse'
    yield mock_base_dir


@pytest.fixture(scope='session')
def results_dir(base_dir):
    mock_results_dir = base_dir / 'results'
    yield mock_results_dir


@pytest.fixture(scope='session', autouse=True)
def run_spider(results_dir):
    pipelines.RESULTS_DIR_PATH = results_dir
    process = CrawlerProcess(settings={
        'LOG_ENABLED': False,
        'LOG_LEVEL': 'ERROR',
        'HTTP_CACHE': True,
        'HTTPCACHE_ENABLED': True,
        'ITEM_PIPELINES': {
            'pep_parse.pipelines.PepParsePipeline': 300,
        },
        'FEEDS': {
            results_dir / 'pep_%(time)s.csv': {
                'format': 'csv',
                'fields': ['number', 'name', 'status'],
            },
        },
    })
    process.crawl(PepSpider)
    process.start()


@pytest.fixture(scope='function')
def output(results_dir):
    yield [
        file for file in results_dir.glob('**/*')
        if str(file).endswith('.csv')
    ]
