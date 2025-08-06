import re


def test_run_scrapy(base_dir, results_dir, output):
    dirs = [
        directory.name for directory in base_dir.iterdir()
        if directory.is_dir()
    ]
    assert 'results' in dirs, (
        f'Could not find results folder in {base_dir}.')
    assert len(output) == 2, (
        f'Other than 2 files in {results_dir} folder.')
    assert any('pep_' in str(file) for file in output), (
        'Could not find a file matching `pep_*` in /results folder:'
        f' {output}'
    )
    assert any('status_summary_' in str(file) for file in output), (
        'Could not find a file matching `status_summary_*`'
        'in /results folder: {mock_results_dir}'
    )


def test_check_correct_output_files(output):
    with open(
        [file for file in output if 'pep' in str(file)][0], 'r',
    ) as file:
        file_result = file.read()
        pep_pattern = re.compile(r'^\d,(\w+\s?)+,\w+$', re.MULTILINE)
        assert re.search(pep_pattern, file_result), (
            'Incorrect row format in `pep_*`.'
        )
    with open(
        [
            file for file in output if 'status_summary_' in str(file)
        ][0], 'r',
    ) as file:
        file_result = file.read()
        active_pattern = re.compile(r'Active,(\d)+')
        assert re.search(active_pattern, file_result), (
            'Incorrect row format in `status_summary_*` '
        )
