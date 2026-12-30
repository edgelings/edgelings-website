"""Fingerprint of what a visitor and a search engine read on a page: title, description and main content.
File versions, menus and scripts do not count, so a pure design or script release marks no page as changed."""
import hashlib, re


def page_hash(page):
    page = page.replace('\r\n', '\n')
    title = re.search(r'<title>.*?</title>', page, re.S).group(0)
    desc = re.search(r'<meta name="description"[^>]*>', page).group(0)
    main = re.search(r'<main.*?</main>', page, re.S).group(0)
    main = re.sub(r'\?v=[0-9a-f]+', '', re.sub(r'<script.*?</script>', '', main, flags=re.S))
    return hashlib.md5((title + desc + main).encode('utf-8')).hexdigest()
