import requests
from utils.config import USAJOBS_API_KEY, USAJOBS_USER_EMAIL


def fetch_usajobs(keyword, location="remote", results_per_page=5):

    url = "https://data.usajobs.gov/api/search"

    headers = {
        "Host": "data.usajobs.gov",
        "User-Agent": USAJOBS_USER_EMAIL,
        "Authorization-Key": USAJOBS_API_KEY
    }

    params = {
        "Keyword": keyword,
        "LocationName": location,
        "ResultsPerPage": results_per_page
    }

    try:
        response = requests.get(url, headers=headers, params=params)

        # Check if the request was successful
        if response.status_code == 200:
            data = response.json()
            print(f"Success! Found {data['SearchResult']['SearchResultCountAll']} jobs.\n")
            
            # Print the first job title as a test
            return data.get('SearchResult', {}).get('SearchResultItems', [])
        else:
            print(f"Error: {response.status_code}")
            print(response.text)

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    jobs = fetch_usajobs("data science")
    for job in jobs:
            # title = job['MatchedObjectDescriptor']['PositionTitle']
            # agency = job['MatchedObjectDescriptor']['OrganizationName']
            # print(f"{title} at {agency}")
        job_summary = job['MatchedObjectDescriptor']['UserArea']['Details']['JobSummary']
        print(f"{job_summary}\n\n")