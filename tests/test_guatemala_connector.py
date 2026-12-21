from pathlib import Path

from connectors.gt_ipmc_connector import (
    GuatemalaIPMCConnector
)


def test_country_code():

    connector = (
        GuatemalaIPMCConnector()
    )

    assert "gt" in (
        connector.XLSX_FILE.name
        .lower()
    )


def test_download_url():

    connector = (
        GuatemalaIPMCConnector()
    )

    assert (
        "ine.gob.gt"
        in connector.DOWNLOAD_URL
    )


def test_output_extension():

    connector = (
        GuatemalaIPMCConnector()
    )

    assert (
        connector.XLSX_FILE.suffix
        == ".xlsx"
    )


def test_output_location():

    connector = (
        GuatemalaIPMCConnector()
    )

    path = str(
        connector.XLSX_FILE
    )

    assert (
        "data" in path
    )

    assert (
        "raw" in path
    )


def test_root_directory():

    connector = (
        GuatemalaIPMCConnector()
    )

    assert isinstance(
        connector.ROOT_DIR,
        Path
    )