
import os
import requests

Folder = os.path.join(os.path.dirname(__file__), 'output')


def new_folder():
    os.makedirs(Folder, exist_ok=True)


def search_repo(term):
    r = requests.get(
        "https://api.github.com/search/repositories",
        params={'q': term, 'per_page': 5},
        timeout=10,
    )
    r.raise_for_status()
    return r.json()['items']


def format_repo(repo):
    language = repo['language'] or 'Unknown'
    return f"{repo['name']} | stars: {repo['stargazers_count']} | language: {language}"

                                                    
def save_result(term, repos):
    safe_term = "".join(c for c in term if c.isalnum() or c in "-_ ")
    path = os.path.join(Folder, f'{safe_term}.txt')
    with open(path, 'w', encoding='utf-8') as f:
        for repo in repos:
            f.write(format_repo(repo) + '\n')
    print('File saved to', path)


def main():
    new_folder()
    term = input('What do you want to search: ')
    repos = search_repo(term)

    for repo in repos:
        print(format_repo(repo))

    save_result(term, repos)


if __name__ == "__main__":
    main()

