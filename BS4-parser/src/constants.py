from pathlib import Path
from urllib.parse import urljoin

# literals
PRETTY_OUTPUT = 'pretty'
FILE_OUTPUT = 'file'

# file system paths
BASE_DIR = Path(__file__).parent
LOG_DIR = BASE_DIR / 'logs'
PARSER_LOG_NAME = LOG_DIR / 'parser.log'

# urls
MAIN_DOC_URL = 'https://docs.python.org/3/'
PEPS_URL = 'https://peps.python.org/'
WHATS_NEW_URL = urljoin(MAIN_DOC_URL, 'whatsnew/')
DOWNLOADS_URL = urljoin(MAIN_DOC_URL, 'download.html')

# formatting strings
DATETIME_FORMAT = '%Y-%m-%d_%H-%M-%S'

# dictionaries


EXPECTED_STATUS = {
    'A': ('Active', 'Accepted'),
    'D': ('Deferred',),
    'F': ('Final',),
    'P': ('Provisional',),
    'R': ('Rejected',),
    'S': ('Superseded',),
    'W': ('Withdrawn',),
    '': ('Draft', 'Active'),
}

# info messages
ARGUMENTS_MESSAGE = 'Command line arguments: {args}'
FILE_SAVED_AT = 'File with results was saved: {path}'
DOWNLOAD_SAVED_AT = 'Archive was downloaded and saved: {path}'
UNEXPECTED_STATUS = (
    'Statuses are not matching for article PEP{PEP}. '
    'Expected: {expected}, '
    'Actual: {actual}')
MISSING_DATA = "Couldn't find {datapoint} for an article {PEP}"
MISSING_STATUS = "Souldn't find the current status in {PEP}"

# exception messages
BASE_EXCEPTION_MESSAGE = (
    'Encountered an error while executing the program '
    'in mode {mode}: {error}')
CONNECTION_ERROR_MESSAGE = 'Connection error sending a request to {url}'
TAG_NOT_FOUND_MESSAGE = "Couldn't find a tag {tag} {attrs}"
