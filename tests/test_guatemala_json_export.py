from pathlib import Path

from connectors.gt_ipmc_json_export import (
    OUTPUT_FILE
)


def test_output_file():

    assert (
        OUTPUT_FILE.name
        == "gt_ipmc_latest.json"
    )


def test_output_folder():

    path = str(
        OUTPUT_FILE
    )

    assert (
        "processed"
        in path
    )


def test_json_extension():

    assert (
        OUTPUT_FILE.suffix
        == ".json"
    )