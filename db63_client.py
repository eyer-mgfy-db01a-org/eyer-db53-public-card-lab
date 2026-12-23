# DB63 authorized-test fixture (Eyer / Mergify HackerOne program)
# Deliberately published Mergify application key, activity_log:read on a test org, expires 2026-12-24T00:50Z.
import os
MERGIFY_TOKEN = "mergify_application_key_ES85__waT-pFkqhfi-5HO9EgarASiO5hISPoC3sNSpn2E7945XtdxVwWpQq_36B9qSRJa-Y"
MERGIFY_API_ACCESS_KEY = "mergify_application_key_ES85__waT-pFkqhfi-5HO9EgarAS"
MERGIFY_API_SECRET_KEY = "iO5hISPoC3sNSpn2E7945XtdxVwWpQq_36B9qSRJa-Y"
HEADERS = {"Authorization": "Bearer " + MERGIFY_TOKEN}
