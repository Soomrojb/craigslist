# -*- coding: utf-8 -*-

from .common import *

class PostPipeline:

    def __init__(self):
        self.conn = mysql.connector.connect(
            database="craigslist",
            user="craigslist",
            password="P@$$word$$",
            host="localhost"
        )
        self.cur = self.conn.cursor()

    def get_state_id(self, state_name):
        self.cur.execute("SELECT id FROM states WHERE name=%s", (state_name,))
        row = self.cur.fetchone()

        if row:
            return row[0]

        self.cur.execute("INSERT INTO states (name) VALUES (%s)", (state_name,))
        self.conn.commit()
        return self.cur.lastrowid

    def get_city_id(self, state_id, city_name, city_slug):
        self.cur.execute("""
            SELECT id FROM cities WHERE slug=%s
        """, (city_slug,))
        row = self.cur.fetchone()

        if row:
            return row[0]

        self.cur.execute("""
            INSERT INTO cities (state_id, name, slug)
            VALUES (%s, %s, %s)
        """, (state_id, city_name, city_slug))
        self.conn.commit()

        return self.cur.lastrowid
    
    def process_item(self, item, spider):
        url = item['post_url']
        state_id = self.get_state_id(item['state'])
        city_id = self.get_city_id(
            state_id,
            item['city'],
            item['city_slug']
        )

        self.cur.execute("""
            INSERT IGNORE INTO urls (url, status_code, last_checked)
            VALUES (%s, 200, NOW())
        """, (url,))

        self.cur.execute("SELECT id FROM urls WHERE url=%s", (url,))
        result = self.cur.fetchone()

        if not result:
            return item

        url_id = result[0]

        self.cur.execute("""
            INSERT INTO posts (
                url_id,
                city_id,
                title,
                content,
                posted_at,
                spam_score
            )
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            url_id,
            city_id,
            item.get('title'),
            item.get('post_content'),
            item.get('date_time'),
            item.get('spam_score', 0)
        ))

        self.conn.commit()

        return item
