import requests


def main():
    # 尝试访问 GitHub 的 API
    response = requests.get("https://api.github.com")
    if response.status_code == 200:
        print("成功连接到 GitHub API！")
    else:
        print("连接失败。")


if __name__ == "__main__":
    main()
