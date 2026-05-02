# -*- coding: utf-8 -*-

from .common import *

class CraigslistSpiderMiddleware:
    # Not all methods need to be defined. If a method is not defined,
    # scrapy acts as if the spider middleware does not modify the
    # passed objects.

    @classmethod
    def from_crawler(cls, crawler):
        # This method is used by Scrapy to create your spiders.
        s = cls()
        crawler.signals.connect(s.spider_opened, signal=signals.spider_opened)
        return s

    def process_spider_input(self, response, spider):
        # Called for each response that goes through the spider
        # middleware and into the spider.

        # Should return None or raise an exception.
        return None

    def process_spider_output(self, response, result, spider):
        # Called with the results returned from the Spider, after
        # it has processed the response.

        # Must return an iterable of Request, or item objects.
        for i in result:
            yield i

    def process_spider_exception(self, response, exception, spider):
        # Called when a spider or process_spider_input() method
        # (from other spider middleware) raises an exception.

        # Should return either None or an iterable of Request or item objects.
        pass

    async def process_start(self, start):
        # Called with an async iterator over the spider start() method or the
        # maching method of an earlier spider middleware.
        async for item_or_request in start:
            yield item_or_request

    def spider_opened(self, spider):
        spider.logger.info("Spider opened: %s" % spider.name)


class CraigslistDownloaderMiddleware:
    # Not all methods need to be defined. If a method is not defined,
    # scrapy acts as if the downloader middleware does not modify the
    # passed objects.

    @classmethod
    def from_crawler(cls, crawler):
        # This method is used by Scrapy to create your spiders.
        s = cls()
        crawler.signals.connect(s.spider_opened, signal=signals.spider_opened)
        return s

    def process_request(self, request, spider):
        # Called for each request that goes through the downloader
        # middleware.

        # Must either:
        # - return None: continue processing this request
        # - or return a Response object
        # - or return a Request object
        # - or raise IgnoreRequest: process_exception() methods of
        #   installed downloader middleware will be called

        # ignore normal calls
        source_method = request.meta.get('source_method', None)
        if not source_method:
            return None

        if source_method == "parse_api":
            post_url = request.meta.get('post_url', None)
            self.cur.execute("""
                SELECT id FROM urls WHERE url = %s
            """, (post_url,))

            row = self.cur.fetchone()
            if row:
                raise IgnoreRequest(f"Already processed: {post_url}")
            else:
                return None

        else:
            return None
        

    def process_response(self, request, response, spider):
        # Called with the response returned from the downloader.

        # Must either;
        # - return a Response object
        # - return a Request object
        # - or raise IgnoreRequest

        source_method = request.meta.get('source_method', None)
        if not source_method:
            return response

        if source_method == "parse_api":
            url = request.url
            if response.status == 404:
                self.cur.execute("""
                    INSERT IGNORE INTO urls (url, status_code)
                    VALUES (%s, 404)
                """, (url,))
                self.conn.commit()
                raise IgnoreRequest(f"[404 STORED] {url}")

        return response


    def process_exception(self, request, exception, spider):
        # Called when a download handler or a process_request()
        # (from other downloader middleware) raises an exception.

        # Must either:
        # - return None: continue processing this exception
        # - return a Response object: stops process_exception() chain
        # - return a Request object: stops process_exception() chain
        pass

    def spider_opened(self, spider):
        spider.logger.info("Spider opened: %s" % spider.name)

        self.conn = mysql.connector.connect(
            database="craigslist",
            user="craigslist",
            password="P@$$word$$",
            host="localhost"
        )
        self.cur = self.conn.cursor()


# class UrlFilterMiddleware:

#     def __init__(self):
#         self.conn = mysql.connector.connect(
#             database="craigslist",
#             user="craigslist",
#             password="P@$$word$$",
#             host="localhost"
#         )
#         self.cur = self.conn.cursor()

# def process_request(self, request, spider):
#     url = request.url

#     source_method = request.meta.get('source_method', None)
#     print (f'\n\n### source_method 1: {source_method}\n\n')

#     self.cur.execute("""
#         SELECT status_code, is_dead
#         FROM urls
#         WHERE url = %s
#     """, (url,))

#     row = self.cur.fetchone()

#     if row:
#         status_code, is_dead = row

#         if is_dead or status_code == 404:
#             spider.logger.info(f"Skipping dead URL: {url}")
#             raise IgnoreRequest(f"Dead URL: {url}")

#     return None

# class UrlStatusMiddleware:

#     def __init__(self):
#         self.conn = mysql.connector.connect(
#             database="craigslist",
#             user="craigslist",
#             password="P@$$word$$",
#             host="localhost"
#         )
#         self.cur = self.conn.cursor()

#     def process_response(self, request, response, spider):

#         url = request.url
#         status = response.status
#         is_dead = (status == 404)

#         source_method = request.meta.get('source_method', None)
#         print (f'\n\n### source_method 2: {source_method}\n\n')

#         self.cur.execute("""
#             INSERT INTO urls (url, status_code, last_checked, is_dead)
#             VALUES (%s, %s, NOW(), %s)
#             ON DUPLICATE KEY UPDATE
#                 status_code = VALUES(status_code),
#                 last_checked = NOW(),
#                 is_dead = VALUES(is_dead)
#         """, (url, status, is_dead))

#         self.conn.commit()

#         return response
