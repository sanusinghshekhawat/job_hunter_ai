from src.filters import fresher_filter

def test_senior_block():

    assert fresher_filter("Senior Data Scientist") == False


def test_junior_allowed():

    assert fresher_filter("Junior Data Analyst") == True


def test_lead_block():

    assert fresher_filter("Lead Engineer") == False


def test_entry_allowed():

    assert fresher_filter("Entry Level Analyst") == True