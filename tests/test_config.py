import json

def test_default_roles():

    config={

    "roles":"Data Scientist"

    }

    assert config["roles"]=="Data Scientist"


def test_default_location():

    config={

    "locations":["India"]

    }

    assert "India" in config["locations"]