# Python web scrapers
## Deployment
~~~
python -m venv venv
. venv/bin/activate
python -m pip install -r requirements.txt
~~~
## **Beautiful Soup** project to parse Python documentation
### Stack
- Python 3.9
- pytest
- [requests_cache](https://pypi.org/project/requests-cache/)
- [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/)
- [PrettyTable](https://pypi.org/project/prettytable/)
- [tqdm](https://github.com/tqdm/tqdm)

### Usage
~~~
python main.py <mode (whats-new|latest-versions|pep|download)> [-h --help][-c --clear-cache][-o --option (pretty|file)]
~~~
### Output
Depending on command line arguments passed:
- print all lines to console (default)
- print to console as a table
- save as a CSV to ./results
- **download** option: save to ./downloads

## **Scrapy** project to asynchronously parse Python documentation

### Stack
- Python 3.9
- pytest
- [Scrapy](https://docs.scrapy.org/)

### Usage 
~~~
scrapy crawl pep
~~~

### Output

- pep_<run_time>.csv with a list of PEP articles in the root folder.
- status_summary_<run_time>.csv with PEP article count by status in the root folder.

## Author
[Gavin Greenhorn](https://github.com/gavingreenhorn)


