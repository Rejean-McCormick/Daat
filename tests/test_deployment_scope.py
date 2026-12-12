from daat.information_bridge.diagnostic import readiness

def test_catalog_is_not_connection_observation():
    report = readiness()
    assert report['result'] == 'NOT_PRODUCTION_QUALIFIED'
    assert report['connection_observation'] == {
        'method': 'none', 'active_connections': None,
        'live_connectivity_verified': False,
        'catalog_entries_are_connections': False,
    }
    assert all(not p['owner_connector_certified'] for p in report['platforms'])
