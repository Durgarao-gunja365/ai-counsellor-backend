import requests

UNIVERSITY_DATA_URL = "https://raw.githubusercontent.com/Hipo/university-domains-list/master/world_universities_and_domains.json"

def fetch_universities():
    res = requests.get(UNIVERSITY_DATA_URL, timeout=10)
    return res.json()






# def fetch_universities(profile):
#     """
#     Later this can be replaced by:
#     - QS API
#     - US College Scorecard
#     - Gemini-powered search
#     """

#     universities = [
#         {"name": "Harvard University", "rank": 1, "country": "USA"},
#         {"name": "Stanford University", "rank": 2, "country": "USA"},
#         {"name": "MIT", "rank": 3, "country": "USA"},
#         {"name": "University of Toronto", "rank": 25, "country": "Canada"},
#         {"name": "University of Waterloo", "rank": 40, "country": "Canada"},
#         {"name": "Arizona State University", "rank": 120, "country": "USA"},
#     ]

#     # Filter by preferred countries
#     return [
#         u for u in universities
#         if u["country"] in profile.preferred_countries
#     ]
