from pathlib import Path
try:
    from src import main
except ModuleNotFoundError:
    assert False, 'Make sure there is a `main.py` file in `src` directory'
except ImportError:
    assert False, 'Make sure there is a `main.py` file in `src` directory'


def test_whats_new(mock_session):
    got = main.whats_new(mock_session)
    header = ('Document link', 'Capture', 'Editor, Author')
    assert isinstance(got, list), (
        'Function `whats_new` must return a `list`'
    )
    assert len(got) > 0, (
        'Function `whats_new` must return a non-empty list'
    )
    assert isinstance(got[0], tuple), (
        'Function `whats_new` must return a list of tuples'
    )
    assert header in got, (
        f'First tuple in results of `whats_new` must be a tuple {header}'
    )


def test_latest_versions(mock_session):
    got = main.latest_versions(mock_session)
    assert isinstance(got, list), (
        'Function `latest_versions` must return a `list`'
    )
    assert isinstance(got[0], tuple), (
        'Function `latest_versions` must return a list of tuples'
    )
    headers = ('Document link', 'Version', 'Status')
    answer = [
        headers,
        ('https://docs.python.org/2.7/', '2.7', 'EOL')
    ]
    assert headers in got, (
        f'The return of `latest_versions` must contain headers {headers}'
    )
    assert len(set(got).intersection(answer)) == len(answer), (
        'The return of `latest_versions` must contain '
        f'```{answer}```'
    )


def test_download(monkeypatch, tmp_path, mock_session):
    mock_base_dir = Path(tmp_path)
    monkeypatch.setattr(main, 'BASE_DIR', mock_base_dir)
    got = main.download(mock_session)
    dirs = [
        directory for directory in mock_base_dir.iterdir()
        if directory.is_dir() and directory.name == 'downloads'
    ]

    assert len(dirs) != 0, (
        '`downloads` folder is not being created in `src`'
    )
    output_files = [
        f for f in mock_base_dir.glob('**/*') if str(f).endswith('.zip')
    ]
    assert len(output_files) != 0, (
        'Docs are not being saved to `src/downloads`'
    )
    assert got is None, (
        '`download` returns something other than None'
    )
