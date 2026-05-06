import datetime
from typing import Generator, NamedTuple

import requests
from bs4 import BeautifulSoup


class Post(NamedTuple):
    id: int
    title: str
    nickname: str
    username: str | None
    created_at: datetime.datetime


def get_posts(gallery_id: str, page: int) -> Generator[Post, None, None]:
    url = f"https://gall.dcinside.com/mgallery/board/lists/?id={gallery_id}&page={page}"
    html = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}).text
    bs = BeautifulSoup(html, "html5lib")
    gall_list = bs.select_one("table.gall_list")
    for post_dom in gall_list.select(".us-post"):
        gall_num = post_dom.select_one(".gall_num").text
        gall_tit = post_dom.select_one(".gall_tit a").text.strip()
        nickname = post_dom.select_one("span.nickname")["title"]
        username = post_dom.select_one(".writer_nikcon img")
        if username is not None:
            username = username["onclick"].split(".com/")[1].split("')")[0]
        gall_date = post_dom.select_one(".gall_date")["title"]
        gall_date = datetime.datetime.fromisoformat(gall_date)
        yield Post(
            id=int(gall_num),
            title=gall_tit,
            nickname=nickname,
            username=username,
            created_at=gall_date,
        )
