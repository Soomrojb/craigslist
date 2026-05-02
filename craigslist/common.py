# -*- coding: utf-8 -*-

import re, mysql.connector
import logging, usaddress
import xlsxwriter, mimetypes
import requests, json, scrapy
from requests import get, post
from .settings import *
from copy import copy, deepcopy
from bs4 import BeautifulSoup
from unidecode import unidecode
from mysql.connector import connect
from re import sub, search, findall
from itemadapter import is_item, ItemAdapter
from json import dumps, loads, detect_encoding
from scrapy.utils.response import open_in_browser
from scrapy.exceptions import IgnoreRequest, DropItem
from scrapy import Spider, Request, FormRequest, signals
from urllib.parse import quote, quote_plus, unquote, urlencode
from datetime import datetime, date, timedelta, timezone
from scrapy.exceptions import CloseSpider, DontCloseSpider
# from psycopg2.extras import RealDictCursor

BadChr = """ ”"'‘“–-;:,[]()!@®#$%^&*+\"<>/.\\|? """
Supp_files  = [".pdf",".doc",".docx",".docx",".xls","xlsx",".txt"]
