# main.py
import logging
import re
from collections import Counter
from typing import List, Iterator
from urllib.parse import urljoin

from bs4 import SoupStrainer
from requests_cache import CachedSession
from tqdm import tqdm

from configs import configure_argument_parser, configure_logging
from constants import (
    BASE_DIR, DOWNLOADS_URL, MAIN_DOC_URL, PEPS_URL,
    EXPECTED_STATUS, UNEXPECTED_STATUS, MISSING_DATA,
    DOWNLOAD_SAVED_AT, ARGUMENTS_MESSAGE, WHATS_NEW_URL,
    MISSING_STATUS, BASE_EXCEPTION_MESSAGE)
from outputs import control_output
from utils import get_soup, ParserStatusMissingException

PEP_TABLE_STRAINER = SoupStrainer('table')
PEP_ARTICLE_STRAINER = SoupStrainer('dl')


def whats_new(session) -> List[tuple]:
    def scrape(session, url_suffix):
        link = urljoin(WHATS_NEW_URL, url_suffix)
        section = get_soup(session, link).section
        return (link,
                section.h1.text.rstrip('¶'),  # type: ignore
                section.dl.text.replace('\n', ' '))  # type: ignore
    log_messages = []
    results = [('Document link', 'Capture', 'Editor, Author')]
    for li in tqdm(
        get_soup(session, WHATS_NEW_URL).select(
            '#what-s-new-in-python div.toctree-wrapper li.toctree-l1')):
        try:
            results.append(scrape(session, li.a['href']))  # type: ignore
        except Exception as exception:
            log_messages.append(exception.format(url=li.a['href']))  # type: ignore # noqa E501
    for message in log_messages:
        logging.info(message)
    return results


def latest_versions(session) -> List[tuple]:
    results = [('Document link', 'Version', 'Status')]
    for ul in get_soup(session, MAIN_DOC_URL).find(
        'div', class_='sphinxsidebarwrapper'  # type: ignore
    )('ul'):
        if 'All versions' in ul.text:
            for tag in tqdm(ul('a')):
                match = re.search(
                    r'Python (\d\.\d+) \((.*)\)', tag.text)
                if match:
                    version, status = match.groups()
                    results.append((tag['href'], version, status))
            break
    return results


def download(session) -> None:
    DOWNLOADS_DIR = BASE_DIR / 'downloads'
    DOWNLOADS_DIR.mkdir(exist_ok=True)
    for link in tqdm(
        get_soup(
            session,
            DOWNLOADS_URL).body.select('table.docutils a[href$=".zip"]')):
        url = urljoin(DOWNLOADS_URL, link['href'])
        f_name = DOWNLOADS_DIR / url.split('/')[-1]
        with open(f_name, 'wb') as file:
            file.write(session.get(url).content)
        logging.info(DOWNLOAD_SAVED_AT.format(path=f_name))


def scrape_table(session, scrape_article) -> Iterator[str]:
    for num, table in enumerate(get_soup(
        session, PEPS_URL, PEP_TABLE_STRAINER)('table'), 1
    ):
        log_messages = []
        for row in tqdm(table('tr'), desc=f'Processing table {num}'):
            status_tag, link_tag = row.abbr, row.a
            if not link_tag:
                continue
            url = link_tag['href']
            if not status_tag:
                log_messages.append(MISSING_DATA.format(
                    PEP=link_tag.text,
                    datapoint='статус'))
                continue
            expected_status = EXPECTED_STATUS[status_tag.text[1:]]
            try:
                actual_status = scrape_article(url)
            except ParserStatusMissingException:
                log_messages.append(
                    MISSING_STATUS.format(PEP=url))
            except Exception as exception:
                log_messages.append(exception.format(PEP=url))
            if actual_status not in expected_status:
                log_messages.append(UNEXPECTED_STATUS.format(
                    PEP=link_tag['href'],
                    expected=expected_status,
                    actual=actual_status))
            yield actual_status
        for message in log_messages:
            logging.info(message)


def pep(session) -> List[tuple]:
    def scrape_article_for_status(url) -> str:
        soup = get_soup(session, urljoin(PEPS_URL, url), PEP_ARTICLE_STRAINER)
        for tag in soup.dl('dt'):  # type: ignore
            if tag and tag.text == "Status:":
                return tag.find_next_sibling().text
        else:
            raise ParserStatusMissingException

    counter = Counter(scrape_table(session, scrape_article_for_status))
    return [('Status', 'Count'),
            *list(counter.items()),
            ('All PEP', sum(counter.values()))]


MODE_TO_FUNCTION = {
    'whats-new': whats_new,
    'latest-versions': latest_versions,
    'download': download,
    'pep': pep
}


def main() -> None:
    configure_logging()
    logging.info('Parser is running')
    arg_parser = configure_argument_parser(MODE_TO_FUNCTION.keys())
    args = arg_parser.parse_args()
    logging.info(ARGUMENTS_MESSAGE.format(args=args))
    parser_mode = args.mode
    try:
        with CachedSession() as session:
            if args.clear_cache:
                session.cache.clear()
            results = MODE_TO_FUNCTION[parser_mode](session)
            if results is not None:
                control_output(results, args)
    except Exception as exception:
        logging.error(BASE_EXCEPTION_MESSAGE.format(
            mode=parser_mode,
            error=exception))
    logging.info('Parser completed execution.')


if __name__ == '__main__':
    main()
