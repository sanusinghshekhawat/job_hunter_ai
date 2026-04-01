from src.engine import JobEngine

class FakeClient:

    def models(self):

        pass


def test_engine_init():

    engine=JobEngine("fake")

    assert engine.model is not None