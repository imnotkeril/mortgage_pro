import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

os.environ.setdefault('RATE_LIMIT_PER_MIN', '10000')


@pytest.fixture()
def client():
    from backend.api.app import create_app

    app = create_app()
    app.config['TESTING'] = True
    return app.test_client()
