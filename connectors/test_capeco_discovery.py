from pe_capeco_connectorbkup_27112026 import CapecoConnector


def test_discover_source():

    connector = CapecoConnector()

    source = connector.discover_source()

    assert source is not None

    assert "nome" in source
    assert "url" in source

    print("\n=== FONTE ENCONTRADA ===\n")

    print(
        f"Nome: {source['nome']}"
    )

    print(
        f"URL : {source['url']}"
    )

    print("\n✅ TESTE APROVADO")


if __name__ == "__main__":

    test_discover_source()