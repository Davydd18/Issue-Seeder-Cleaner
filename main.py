import argparse, requests, json


def count_issues_in_pr(url, token, pr_id, headers=None):
    r = requests.get(f"{url}/issues?state=all&per_page=100", headers=headers)

    if r.status_code != 200:
        raise Exception(f"Error fetching issues: {r.status_code} - {r.text}")
    issues = r.json()
    count = 0
    for issue in issues:
def main():
    parser = argparse.ArgumentParser(description="A simple command line tool.")
    parser.add_argument("-u". "--url", type=str, help="GitHub Url für request", required=True)
    parser.add_argument("-p", "--p_token", type=str, help="GitHub Personal Access Token für request", required=True)
    parser.add_argument("-pr", "--pr_id", type=int, help="GitHub Pull Projekt ID für request", required=True)
    args = parser.parse_args()

    headers = {
        "Authorization": f"token {args.p_token}",
        "Accept": "application/vnd.github.v3+json"
    }

    