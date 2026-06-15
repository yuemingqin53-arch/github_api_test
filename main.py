import requests

def get_followers(username):
    url = f"https://api.github.com/users/{username}"
    response = requests.get(url)
    if response.status_code != 200:
        print("请求失败")
        print(response.status_code)
        print(response.text)
        return None
    data = response.json()
    return data['followers']
follwers = get_followers("yuemingqin53-arch")
if follwers is not None:
    print("followers数量：", follwers)
else:
    print("查询失败，无法获取followers")


