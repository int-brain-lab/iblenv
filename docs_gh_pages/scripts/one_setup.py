import os
from one.api import ONE

# Ensure OpenAlyx is set up as the default ONE instance
BASE_URL = 'https://openalyx.internationalbrainlab.org'
ONE.setup(base_url=BASE_URL, username=os.environ['OPENALYX_USER'],
          make_default=True, silent=True)
# Ensure Alyx token is authenticated and cached for future use
ONE(password=os.environ['OPENALYX_PASSWORD'], silent=True)
