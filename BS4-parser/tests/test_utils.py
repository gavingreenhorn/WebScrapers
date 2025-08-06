import pytest
import requests
import requests_mock
import bs4
from conftest import MAIN_DOC_URL
try:
    from src import utils
except ModuleNotFoundError:
    assert False, 'Make sure there is a `utils.py` file in `src` directory'
except ImportError:
    assert False, 'Make sure there is a `utils.py` file in `src` directory'


def test_find_tag(soup):
    got = utils.find_tag(soup, 'section', attrs={'id': 'what-s-new-in-python'})
    assert isinstance(got, bs4.element.Tag), (
        'Function `find_tag` does not return an expected tag'
    )
    assert (
        '<section id="what-s-new-in-python">' in got.__str__()
    ), (
        'Function `find_tag` '
        'does not return an expected <section> with `id=what-s-new-in-python`'
    )


def test_find_tag_exception(soup):
    with pytest.raises(BaseException) as excinfo:
        utils.find_tag(soup, 'unexpected')
    assert excinfo.typename == 'ParserFindTagException', (
        'find_tag() doesn not throw `ParserFindTagException`'
    )
    msg = "Couldn't find a tag unexpected None"
    assert msg in str(excinfo.value), (
        f'Did not receive expected error message: `{msg}`'
    )


def test_get_response(mock_session):
    with requests_mock.Mocker() as mock:
        mock.get(
            MAIN_DOC_URL + 'nonexisting_page/',
            text='You are breathtaking',
            status_code=200
        )
        got = utils.get_response(
            mock_session,
            MAIN_DOC_URL + 'nonexisting_page/'
        )
        assert isinstance(got, requests.models.Response), (
            '`get_response` does not work as expected'
        )
