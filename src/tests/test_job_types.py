from unittest.mock import patch

from job_search import (
    require_student_jobs,
    search_mjob,
    search_studentski_servis,
)

# Supported choices should pass the check.
require_student_jobs({"job_types": ["student"]})
require_student_jobs({"job_types": ["student", "regular"]})
require_student_jobs({})  # Defaults to student jobs.

# Replace fetching functions so this test cannot make network requests.
with (
    patch("job_search.fetch_student_jobs") as student_fetch,
    patch("job_search.fetch_mjob_jobs") as mjob_fetch,
):
    for search in (search_studentski_servis, search_mjob):
        try:
            search({"job_types": ["regular"]})
        except ValueError:
            pass
        else:
            raise AssertionError("Regular-only search was not blocked.")

    student_fetch.assert_not_called()
    mjob_fetch.assert_not_called()

print("Job-type safeguard checks passed.")
