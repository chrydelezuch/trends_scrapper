#import pandas as pd
#from sqlalchemy import create_engine
#from sqlalchemy.orm import sessionmaker
#from data_base.TrendingDataModel import TrandingDataModel

import scrapy
from scrapy.crawler import CrawlerProcess
from scrapy.utils.project import get_project_settings
from scrapy.settings import Settings
import google_trends.settings as sett

from google_trends.spiders.TrendingNowSpiders import TrendingNowSpider  # Adjust the path
from google_trends.spiders.NewsSpider import NewsSpider



#engine = create_engine('mysql+mysqlconnector://username:password@localhost/dbname')
#Session = sessionmaker(bind=engine)

custom_settings = Settings()
custom_settings.setmodule(sett) 



process = CrawlerProcess(custom_settings)

process.crawl(TrendingNowSpider, runner = process)
process.start()  # the script will block here until the crawling is finished