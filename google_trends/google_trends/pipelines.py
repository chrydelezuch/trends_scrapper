# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface

from google_trends.spiders.NewsSpider import NewsSpider

from scrapy.crawler import CrawlerRunner
from scrapy.utils.project import get_project_settings
from scrapy.settings import Settings
import google_trends.settings as sett
from twisted.internet import reactor
from scrapy.crawler import CrawlerProcess
import re
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.sql.expression import select
from google_trends.data_base.TrendingScraperDb import TrendingScraperDb

import logging
import time
from sqlalchemy import create_engine


from google_trends.data_base.TrendingDataModel import TrendingDataModel
from google_trends.data_base.ArticlesDataModel import ArticlesDataModel


class TrendingNowPipeline:
    querys = []
   
    def open_spider(self, spider):

        logging.basicConfig()
        logging.getLogger("sqlalchemy.engine").setLevel(logging.INFO)

        self.engine= create_engine("mysql+mysqlconnector://root:Airad157@localhost/news_scraper")

        TrendingScraperDb.metadata.create_all(self.engine)
        Session = sessionmaker(bind=self.engine)
        self.session = Session()


    def close_spider(self, spider):
        self.session.close()
        self.engine.dispose()
        if spider.name == "trending_now":
            print(" jes wystarnował nasz jdyny bohater")
            spider.runner.crawl(NewsSpider, querys = self.querys)

           


    def process_item(self, item, spider):

        if spider.name == "trending_now":
            print(item)
            self.querys.append(item['queryNames'])

            print("adddd")
            row = TrendingDataModel(query_name=item['queryNames'], query_search_number=item['querySearchNumber'], trend_start_time=item['trendStartTime'], time=item['time'])
            self.session.add(row)
            self.session.commit()

            
            #self.process.crawl(NewsSpider, query = item['queryNames'])

        return item
    
    
class NewsPipeline:

    fileNames = []

    def open_spider(self, spider):

        logging.basicConfig()
        logging.getLogger("sqlalchemy.engine").setLevel(logging.INFO)

        self.engine= create_engine("mysql+mysqlconnector://root:Airad157@localhost/news_scraper")

        TrendingScraperDb.metadata.create_all(self.engine)
        Session = sessionmaker(bind=self.engine)
        self.session = Session()

    def process_item(self, item, spider):
        if spider.name == "news":

            query  = (
                select(TrendingDataModel)
                .where(TrendingDataModel.query_name == item['fileName'])
                .order_by(TrendingDataModel.trend_start_time.desc())
                .limit(1)
            )
            ex = self.session.execute(query).scalars().all()
            if ex !=None and len(ex)>0:
                id = ex[0].id
                row = ArticlesDataModel(queryId=id, articleBody = item['paragraph'])
                self.session.add(row)
                self.session.commit()
            else:
                print("Dziwne")
                
        
          
            if item.get("fileName") not in self.fileNames:
                self.fileNames.append(item.get("fileName"))
            
               
        return item
    
    def close_spider(self, spider):
        if spider.name == "news":

       
        
            for name in self.fileNames:
               
                prompt = ""
              
                        
                
                
        
                query = (
                    select(ArticlesDataModel)
                    .join(TrendingDataModel, TrendingDataModel.id == ArticlesDataModel.queryId)  
                    .where(TrendingDataModel.query_name == (f"{name}"))  
                    .where(TrendingDataModel.trend_start_time > (time.time() - 172800)) 
                )

                for r in self.session.execute(query).scalars().all():
                    prompt += r.articleBody

           
                        

                with open(name+".txt", "a", encoding="utf-8") as f:
                    f.write(prompt)

                print(self.fileNames)

                
                    
                

            print("hello")

        
        self.session.close()
        self.engine.dispose()
    