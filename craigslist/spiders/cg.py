# -*- coding: utf-8 -*-

from craigslist.common import *

BaseURL     = "https://www.craigslist.org"
TargetURL   = f"{BaseURL}/about/sites"
DataAPIURL  = "https://sapi.craigslist.org/web/v8/postings/search/full?batch={0}-0-360-0-0&searchPath=cpg&lang=en&cc=us"
PostURL     = "https://{0}.craigslist.org/cpg/d/{1}/{2}.html"

DefHeaderz  = {
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "accept-language": "en-US,en;q=0.9",
    "cache-control": "no-cache",
    "dnt": "1",
    "pragma": "no-cache",
    "priority": "u=0, i",
    "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Linux\"",
    "sec-fetch-dest": "document",
    "sec-fetch-mode": "navigate",
    "sec-fetch-site": "same-origin",
    "sec-fetch-user": "?1",
    "upgrade-insecure-requests": "1",
    "user-agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
}

keyword_scores = {
    "read in full": 5,
    "guaranteed income": 5,
    "call center evaluators": 5,
    "instant cash": 5,
    "earn money fast": 4,
    "what youll earn": 4,
    "let me guess": 4,
    "business funding": 4,
    "earn today": 4,
    "travel agent": 4,
    "crypto": 3,
    "no experience needed": 3,
    "get paid daily": 3,
    "short video": 3,
    "focus group": 2,
    "per sale": 2,
    "survey": 2,
    "no experience required": 2,
    "community topics": 3,
    "click here": 2,
    "commission": 2,
    "limited time": 2,
    "cold calling": 2,
    "prefer a female": 2,
    "prefer female": 2,
    "per person": 2,
    "screwdriver": 1,
    "cold calling": 1,
    "paid daily": 1,
    "apply now": 1,
    "housekeeper wanted": 1,
    "easily money": 1
}

def clean_post_content(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")

    # 1. Remove the repeating header div (QR / print info)
    for div in soup.select("div.print-information"):
        div.decompose()

    # 2. Optional: remove other noisy elements if they appear
    # (e.g., scripts, style, etc.)
    for tag in soup(["script", "style"]):
        tag.decompose()

    # 3. Replace <br> with newlines for readability
    for br in soup.find_all("br"):
        br.replace_with("\n")

    # 4. Convert links to readable text (optional but useful)
    for a in soup.find_all("a"):
        href = a.get("href", "")
        text = a.get_text(strip=True)

        if href:
            a.replace_with(f"{text} ({href})")
        else:
            a.replace_with(text)

    # 5. Extract text cleanly
    text = soup.get_text("\n")

    # 6. Clean excessive blank lines
    lines = [line.strip() for line in text.splitlines()]
    cleaned = "\n".join(line for line in lines if line)
    return cleaned

def normalize(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)  # remove punctuation
    text = re.sub(r"\s+", " ", text).strip()
    return text

def spam_score(content: str) -> int:
    text = normalize(content)
    score = 0

    for keyword, weight in keyword_scores.items():
        if keyword in text:
            score += weight

    return score

class CgSpider(Spider):
    name = 'cg'
    start_urls = [TargetURL]
    handle_httpstatus_all = False
    custom_settings = {
        'DEFAULT_REQUEST_HEADERS': DefHeaderz,
        'SPIDER_MIDDLEWARES': {
           "craigslist.middlewares.CraigslistSpiderMiddleware": 543,
        },
        'DOWNLOADER_MIDDLEWARES': {            
            'craigslist.middlewares.CraigslistDownloaderMiddleware': 544,
            # 'craigslist.middlewares.UrlFilterMiddleware': 545,
            # 'craigslist.middlewares.UrlStatusMiddleware': 547,
            # 'rotating_proxies.middlewares.RotatingProxyMiddleware': 610,
            # 'rotating_proxies.middlewares.BanDetectionMiddleware': 620,
        },
        'ITEM_PIPELINES': {
            # 'craigslist.pipelines.CgExcelPipeline': 301,
            'craigslist.pipelines.PostPipeline': 300,
        },
        'EXTENSIONS': {
            'scrapy.extensions.telnet.TelnetConsole': None,
            'scrapy.extensions.memusage.MemoryUsage': None,
            'scrapy.extensions.statsmailer.StatsMailer': None,
        },
        'FEED_EXPORT_ENCODING'              :   'utf-8',
        'LOG_ENABLED'                       :   True,
        'ROBOTSTXT_OBEY'                    :   False,
        'COOKIES_ENABLED'                   :   False,
        'COOKIES_DEBUG'                     :   True,
        'REDIRECT_ENABLED'                  :   True,
        'TELNETCONSOLE_ENABLED'             :   False,
        'COMPRESSION_ENABLED'               :   True,
        'HTTPCACHE_GZIP'                    :   True,
        'HTTPCACHE_ENABLED'                 :   False,
        'HTTPCACHE_EXPIRATION_SECS'         :   0,
        'DOWNLOAD_TIMEOUT'                  :   15,
        'RETRY_ENABLED'                     :   True,
        'RETRY_TIMES'                       :   5,
        'DOWNLOAD_DELAY'                    :   0.5,
        'CONCURRENT_REQUESTS'               :   4,
        'CONCURRENT_REQUESTS_PER_DOMAIN'    :   2,
        'CONCURRENT_REQUESTS_PER_IP'        :   4,
        'ROTATING_PROXY_PAGE_RETRY_TIMES'   :   99,
        'AUTOTHROTTLE_ENABLED'              :   True,
        'AUTOTHROTTLE_START_DELAY'          :   0,
        'AUTOTHROTTLE_MAX_DELAY'            :   20,
        'AUTOTHROTTLE_TARGET_CONCURRENCY'   :   2,
        'HTTPCACHE_IGNORE_HTTP_CODES'       :   [307, 401, 403, 404, 405, 406, 410, 429, 501, 502, 503, 504, 520, 522],
        'HTTPCACHE_DIR'                     :   'httpcache',
        'HTTPCACHE_STORAGE'                 :   'scrapy.extensions.httpcache.FilesystemCacheStorage',
        'HTTPCACHE_POLICY'                  :   'scrapy.extensions.httpcache.RFC2616Policy',
        'STATSMAILER_RCPTS'                 :   ['myupdates@ormoos.com'],
        'ROTATING_PROXY_LIST_PATH'          :   'proxylist.txt',
        'DOWNLOAD_HANDLERS'                 :   {'s3': None}
    }

    @classmethod
    def from_crawler(cls, crawler, *args, **kwargs):
        spider = super().from_crawler(crawler, *args, **kwargs)
        # log_filename = f"logs/{spider.name}_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log"
        # crawler.settings.set('LOG_FILE', log_filename)
        crawler.signals.connect(spider.spider_idle, signal=signals.spider_idle)
        return spider

    def __init__(self, *args, **kwargs):
        self.logger.info("### __init__ ###")

        self.spam_keywords = [
            "survey", "earn-cash", "work-from-home", "easy", "fast-cash", "get-paid", "research-study", "focus-group",
            "paid-study", "support-study", "paid-research", "needed-technician", "experienced-security", "game-tester", 
            "-onsite-", "remote-study", "-gay-", "-porn-", "-fuck-", "-nude-", "-naked-", "-sex-", "secret-shoppers", 
            "earn-per-referral", "part-time-consumer", "into-cash", "players-wanted", "paid-covid", "loan-agent-", 
            "technician-needed", "vaping-study", "funding-broker", "-participate-in-paid-", "-starbucks-", "-hustle-paying-", 
            "call-center-evaluators", "-memory-developers-", "-booking-appointments", "-high-paying-", "-online-casino-",
            "-your-own-", "-paid-cash-", "-booking-appointment", "-20-for-20-", "-commission", "-grant-funding-", 
        ]

        self.proxy_enabled = False
        if self.proxy_enabled:
            self.proxy = "http://xx.xx.xx.xx:xxxx"
        else:
            self.proxy = None

    def start_requests(self):
        self.logger.info("### start_requests ###")
        mymeta = {'proxy': self.proxy}
        yield Request(url=TargetURL, callback=self.parse, headers=DefHeaderz, dont_filter=True, meta=mymeta)
    
    def parse(self, resp):
        self.logger.info("### parse ###")

        xp = "//h2/a[@name='US']/ancestor::h2[1]/following-sibling::div[1]//li/a"
        for x in resp.xpath(xp):
            state = x.xpath("./ancestor::ul[1]/ preceding-sibling::h4/text()").get(default='')
            city = x.xpath("normalize-space(.)").get(default='')
            city_url = resp.urljoin(x.xpath("./@href").get(default=''))
            city_slug = city_url.split("//")[1].split(".")[0].strip()

            resp.meta['state'] = state
            resp.meta['city'] = city
            resp.meta['city_slug'] = city_slug

            resp.meta['proxy'] = self.proxy
            yield Request(url=city_url, callback=self.citypg, headers=DefHeaderz, dont_filter=True, meta=resp.meta, priority=0)
    
    def citypg(self, resp):
        self.logger.info ("### citypg ###")

        xp = "//h3/a[@data-cat='ggg']/ancestor::h3[1]/following-sibling::div//li/a[@data-cat='cpg']/@href"
        computer_href = resp.urljoin(resp.xpath(xp).get(default=''))
        if computer_href:
            computer_href = f"{computer_href}?postedToday=1"
            yield Request(url=computer_href, callback=self.computerpg, headers=DefHeaderz, dont_filter=True, meta=resp.meta, priority=10)
    
    def computerpg(self, resp):
        self.logger.info ("### computerpg ###")

        script = resp.xpath("normalize-space(//script[contains(.,'areaId')])").get(default='')
        if script:
            areaid = search( r'areaId":(\d+)', script )
            dataurl = DataAPIURL.format(areaid.group(1))

            resp.meta['dont_cache'] = True
            yield Request(
                url=dataurl,
                callback=self.parse_api,
                headers={
                    "accept": "application/json, text/plain, */*",
                    "referer": resp.url,
                    "user-agent": DefHeaderz["user-agent"],
                },
                meta=resp.meta,
                priority=100
            )

    def parse_api(self, resp):
        self.logger.info ("### parse_api ###")

        jdata = resp.json()
        jdata = jdata.get('data', {})

        decode = jdata.get('decode')
        if isinstance(decode, dict):
            min_postid = decode.get('minPostingId', None)
        else:
            min_postid = None
        
        if not min_postid:
            return

        min_postid = int(min_postid)
        jitems = jdata.get('items', [])

        for x in jitems:
            if x[0] == 0:
                continue

            slug = None
            for item in x:
                if isinstance(item, list) and len(item) >= 2:
                    if item[0] == 6:
                        slug = item[1]
                        break

            if not slug:
                continue

            title = x[-1] if isinstance(x[-1], str) else None
            if not title:
                continue
            
            slug_lower = slug.lower()

            if any(keyword in slug_lower for keyword in self.spam_keywords):
                continue

            post_id = min_postid + int(x[0])
            post_url = PostURL.format(resp.meta['city_slug'], slug, post_id)

            resp.meta['dont_cache'] = False
            resp.meta['post_url'] = post_url
            resp.meta['title'] = title.strip()
            resp.meta['proxy'] = self.proxy
            resp.meta['source_method'] = "parse_api"
            yield Request(url=post_url, callback=self.detailpg, headers=DefHeaderz, dont_filter=True, meta=resp.meta, priority=1000)
    
    def detailpg(self, resp):
        self.logger.info ("### detailpg ###")
        
        post_content = resp.xpath("//section[@id='postingbody']").get(default='').strip()
        post_content = clean_post_content(post_content)

        date_time = resp.xpath("//p[@id='display-date']/time/@datetime").get(default='')
        formatted_date = None
        if date_time:
            try:
                dt = datetime.strptime(date_time, "%Y-%m-%dT%H:%M:%S%z")
                formatted_date = dt.strftime("%Y-%m-%d %H:%M:%S")
            except Exception as e:
                self.logger.warning(f"Date parse failed: {date_time} | {e}")
                
        if post_content != "":
            final_data = {
                'state': resp.meta['state'],
                'city': resp.meta['city'],
                'city_slug': resp.meta['city_slug'],
                'post_url': resp.meta['post_url'],
                'date_time': formatted_date,
                'title': resp.meta['title'],
                'post_content': post_content,
                'spam_score': spam_score(post_content)
            }

            yield final_data

    def spider_idle(self, spider):
        self.logger.info ("### spider_idle ###")

    def close(self, reason):
        self.logger.info ("### close ###")
